import zipfile,re
import xml.etree.ElementTree as ET
NS='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
def cols(ref):
    m=re.match(r'([A-Z]+)',ref); s=0
    for ch in m.group(1): s=s*26+ord(ch)-64
    return s-1
def read(path):
    z=zipfile.ZipFile(path)
    shared=[]
    if 'xl/sharedStrings.xml' in z.namelist():
        r=ET.fromstring(z.read('xl/sharedStrings.xml'))
        for si in r.findall(NS+'si'):
            shared.append(''.join(t.text or '' for t in si.iter(NS+'t')))
    wb=ET.fromstring(z.read('xl/workbook.xml'))
    rels={}
    if 'xl/_rels/workbook.xml.rels' in z.namelist():
        rr=ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))
        for rel in rr: rels[rel.get('Id')]=rel.get('Target')
    out={}
    for sh in wb.find(NS+'sheets'):
        name=sh.get('name'); rid=sh.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')
        tgt=rels.get(rid,'')
        p='xl/'+tgt.lstrip('/').replace('xl/','')
        if p not in z.namelist():
            p=[n for n in z.namelist() if n.endswith(tgt.split('/')[-1])][0]
        root=ET.fromstring(z.read(p)); grid=[]
        for row in root.iter(NS+'row'):
            cells={}
            for c in row.findall(NS+'c'):
                t=c.get('t'); v=c.find(NS+'v'); isx=c.find(NS+'is')
                if t=='s' and v is not None: val=shared[int(v.text)]
                elif t=='inlineStr' and isx is not None: val=''.join(x.text or '' for x in isx.iter(NS+'t'))
                elif v is not None: val=v.text
                else: val=''
                cells[cols(c.get('r'))]=val
            n=max(cells)+1 if cells else 0
            grid.append([cells.get(i,'') for i in range(n)])
        out[name]=grid
    return out
