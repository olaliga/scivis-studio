import json,pathlib
s=json.load(open('plasma/scene.json'))
s.update(title='KV cache during generation',tag='02     /     CAUSAL SELF-ATTENTION',shape=[1,8,3,64],camera=dict(origin=[157,400],scale=.94,azimuth=65,elevation=30),objects=[],notes=[
 ['ion','Prefill','Compute prompt K and V in parallel.','Use causal attention at each layer.'],
 ['neutral','First prediction','The final prompt position supplies','logits for sampling token 4.'],
 ['product','Decode','Project token 4 into Q, K and V.','Append its K and V to the cache.'],
 ['mask','Reuse','The new query attends to all four','keys and combines their values.']])
for j in range(2):
 for row,key in enumerate('KV'):
  for i in range(3+j):
   s['objects'].append([f'{j}-{key}{i}','product' if i==3 else ['ion','neutral'][row],j*350+i*81,row*93-j*163,0,73,83,41])
for name in ['kv','executive']:
 p=pathlib.Path(name)
 p.mkdir(exist_ok=True)
 s['sceneId']=name
 if name=='executive':
  s.update(audience=name,title='How the KV cache saves work',notes=[
  ['ion','Read the prompt','The model saves information about','each token as a key and a value.'],
  ['neutral','Generate a token','The model uses the prompt to','predict what comes next.'],
  ['product','Extend the cache','Only the new token needs a fresh','key and value at each layer.'],
  ['mask','The trade-off','Reusing earlier work saves compute.','A longer cache uses more memory.']])
 (p/'scene.json').write_text(json.dumps(s,indent=2))
