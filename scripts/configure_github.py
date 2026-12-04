"""Generate Colab links only after the user supplies a real repository."""
import argparse,json,re
from pathlib import Path
from urllib.parse import quote
parser=argparse.ArgumentParser()
parser.add_argument('repository',help='OWNER/REPOSITORY')
parser.add_argument('--ref',default='main')
args=parser.parse_args()
if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+',args.repository): parser.error('Use OWNER/REPOSITORY')
if not args.ref.strip() or args.ref.startswith('/') or '..' in args.ref: parser.error('Use an existing branch, tag or commit')
root=Path(__file__).resolve().parents[1]
rows=['# Open in Colab','Publish these notebook paths to the stated repository/ref before sharing.','']
for item in json.loads((root/'catalog.json').read_text()):
    url='https://colab.research.google.com/github/'+args.repository+'/blob/'+quote(args.ref,safe='')+'/'+quote(item['path'],safe='/')
    rows.append('- ['+item['title']+']('+url+')')
(root/'COLAB_LINKS.md').write_text('\n'.join(rows)+'\n',encoding='utf-8')
print('Created COLAB_LINKS.md. Verify publication before distributing.')
