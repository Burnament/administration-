"""Standard geometry export for unranked native exploration; not tournament acceptance."""
import hashlib
import json
from pathlib import Path
import numpy as np
from rasterio.features import shapes
from shapely.geometry import shape,mapping
from shapely.ops import unary_union


def export(masks,times,transform,crs,run,output,model,candidate,sources,limitations):
    output=Path(output)
    if output.exists():raise FileExistsError('Preserve previous diagnostic export')
    output.mkdir(parents=True);features=[];rows=[]
    for time,mask in zip(times,masks,strict=True):
        mask=np.asarray(mask,dtype=bool);parts=[shape(g) for g,v in shapes(mask.astype('uint8'),mask=mask,transform=transform) if v==1]
        g=unary_union(parts) if parts else None
        clipped=bool(mask[0].any() or mask[-1].any() or mask[:,0].any() or mask[:,-1].any())
        rows.append(dict(time_s=float(time),area_m2=float(g.area) if g else 0.,perimeter_m=float(g.length) if g else 0.,boundary_clipped=clipped))
        features.append(dict(type='Feature',properties=dict(time_s=float(time)),geometry=mapping(g) if g else None))
    collection=dict(type='FeatureCollection',coordinate_reference_system=crs,features=features)
    geometry=output/'perimeters.geojson';geometry.write_text(json.dumps(collection,allow_nan=False)+'\n')
    native=Path(run)/'native-run.json';meta=json.loads(native.read_text())
    record=dict(schema_version='1.0.0',purpose='exploratory-native-idealized',model_id=model,candidate_id=candidate,officially_rankable=False,
                engine_commit=meta['engine_commit'],engine_patch_sha256=meta.get('engine_patch_sha256'),native_receipt_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),
                geometry_sha256=hashlib.sha256(geometry.read_bytes()).hexdigest(),geometry_path='perimeters.geojson',coordinate_reference_system=crs,rows=rows,
                native_outputs=[dict(path=Path(s).name,sha256=hashlib.sha256(Path(s).read_bytes()).hexdigest()) for s in sources],limitations=limitations,
                accounting=meta['accounting'])
    (output/'diagnostic.json').write_text(json.dumps(record,indent=2,allow_nan=False)+'\n');return record
