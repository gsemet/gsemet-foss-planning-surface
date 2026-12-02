import json,collections,sys
d=json.load(open(sys.argv[1]))
print("grade",d['grade'],"score",d['score'],"ecosystems",d['ecosystems'],"skippedTargets",d['skippedTargets'])
fs=d['findings']
c=collections.Counter((f.get('severity'),f.get('ruleId'),(f.get('filePath') or '').replace(chr(92),'/')) for f in fs)
for k,v in sorted(c.items(),key=str): print(v,k)
