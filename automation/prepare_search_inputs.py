"""Fetch a tiny weather subset through data_supply for idealized model exploration."""
import argparse
import hashlib
import json
from pathlib import Path
import math
import sys


def prepare(output,commons):
    if output.exists():raise FileExistsError('Preserve existing shared inputs')
    sys.path.insert(0,str(commons/'src'))
    from burnament_data.commons import open_weather,receipt,source
    bbox=[-105.07,39.88,-104.92,40.03];values={};metadata={}
    for variable in ['vs','tmmx','rmin','fm100']:
        with open_weather(variable,'2020-08-14','2020-08-16',bbox,max_cells=1000) as dataset:
            name=next(n for n in dataset.data_vars if 'day' in dataset[n].dims)
            field=dataset[name].load();daily=field.mean(dim=[d for d in field.dims if d!='day']).values.tolist()
            if len(daily)!=3 or not all(math.isfinite(v) for v in daily):raise ValueError('Three complete finite daily values required')
            values[variable]=daily;metadata[variable]=dict(native_variable=name,units=field.attrs.get('units'),source_url=dataset.attrs['burnament_source_url'],selected_cells=field.size)
    selection=dict(bbox=bbox,start='2020-08-14',end='2020-08-16',operator='spatial-mean-per-day-v1',purpose='weather-conditioned idealized exploration, not a historical prediction')
    result=dict(schema_version='1.0.0',values=values,metadata=metadata,receipt=receipt('gridmet',selection,values),source=source('gridmet'),caveats=['Daily variables are held constant within each idealized run, not claimed as hourly weather.','Native sample fuel/terrain remains idealized or upstream-sample data; these are not historical reconstructions.','No FIRED future geometry or VASE labels are model inputs.'])
    output.parent.mkdir(parents=True,exist_ok=True);output.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n');return result


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',type=Path,required=True);p.add_argument('--commons',type=Path,default=Path(__file__).resolve().parents[2]/'data_supply');a=p.parse_args();r=prepare(a.output,a.commons);print(json.dumps(dict(status='prepared',variables=r['metadata'],subset_sha256=r['receipt']['subset_sha256']),indent=2))
