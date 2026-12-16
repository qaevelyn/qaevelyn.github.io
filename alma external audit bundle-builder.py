# Overseer™ ALMA bundle builder: sanitizes the recorded runs and hashes the bundle folder.
# Usage: builder RECORDS_FILE BUNDLE_FOLDER
import json,re,hashlib,os,sys
src,out=sys.argv[1],sys.argv[2]
def red(s): return re.sub("(?i)inova","[REDACTED ORGANIZATION]",s.replace("evelyn.caro.cloud@gmail.com","[PUBLIC LICENSING EMAIL]").replace("evelyn.caro","[PUBLIC LICENSING EMAIL]").replace("/Users/evelyn","~"))
rows=[json.loads(l) for l in open(src,encoding="utf-8")]
os.makedirs(out,exist_ok=True)
open(out+"/runs.jsonl","w",encoding="utf-8").write("".join(red(json.dumps(r,ensure_ascii=False))+chr(10) for r in rows))
print("WROTE",len(rows))
names=sorted(n for n in os.listdir(out) if not n.endswith("SUMS"))
open(out+"/SHA256SUMS","w").write("".join(hashlib.sha256(open(out+"/"+n,"rb").read(-1)).hexdigest(*"")+chr(32)*2+n+chr(10) for n in names))
print("HASHED",len(names),"files")
