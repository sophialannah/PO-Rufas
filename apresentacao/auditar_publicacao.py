"""Read-only comparison of fetched Git trees and scientific evidence."""
import hashlib,json,re,subprocess,xml.etree.ElementTree as ET
from pathlib import Path

def git(*args):return subprocess.check_output(['git',*args]).decode().strip()

def main():
    ref='b4e7c9f';remote='origin/main'
    files=git('ls-tree','-r','--name-only',remote).splitlines()
    expected=['RUFAS/biophysical/animal/ration/linear_diet.py','RUFAS/biophysical/animal/ration/dynamic_linear_optimizer.py','experiments/annual.py','frontend/app.py','frontend/annual.py','frontend/annual_history.py','frontend/usability.py','frontend/requirements.txt','pyproject.toml','constraints-po-rufas.txt','COPYING.txt','COPYING.LESSER.txt','evidencias/frontend_final/usability_full_suite.xml','docs/po_rufas/12-manual.md']
    chapters=[p for p in files if re.fullmatch(r'docs/po_rufas/\d\d-.+\.md',p)]
    expected+=chapters
    missing=[p for p in expected if p not in files]
    assert not missing and len(chapters)==14
    xml=subprocess.check_output(['git','show',remote+':evidencias/frontend_final/usability_full_suite.xml']);suite=ET.fromstring(xml).find('testsuite')
    assert (suite.get('tests'),suite.get('failures'),suite.get('errors'))==('969','0','0')
    licensing=[]
    for record in json.loads(Path('evidencias/correcao_dinamica/licencas_recuperadas.json').read_text()):
        blob=subprocess.check_output(['git','show',remote+':'+record['path']]);actual=hashlib.sha256(blob).hexdigest()
        windows_hash=hashlib.sha256(blob.replace(b'\r\n',b'\n').replace(b'\n',b'\r\n')).hexdigest()
        assert actual==record['sha256'] or windows_hash==record['sha256']
        licensing.append(dict(path=record['path'],git_sha256=actual,recovered_windows_sha256=windows_hash,content_matches_after_line_ending_normalization=True))
    subprocess.run(['git','merge-base','--is-ancestor',ref,remote],check=True)
    published_tree=git('rev-parse',ref+'^{tree}');remote_tree=git('rev-parse',remote+'^{tree}')
    result=dict(date='2026-12-01',local_main=git('rev-parse','main'),remote_main=git('rev-parse',remote),published_commit=git('rev-parse',ref),published_tree=published_tree,main_tree=remote_tree,trees_identical=published_tree==remote_tree,tracked_files=len(files),components=expected,missing_files=missing,chapters=len(chapters),licenses=licensing,junit=dict(suite.attrib))
    out=Path('apresentacao/evidencias/auditoria_github_20261201');out.mkdir(exist_ok=True)
    (out/'arvores_e_componentes.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    if Path('output/auditoria_github_20261201.json').exists():(out/'github.json').write_text(Path('output/auditoria_github_20261201.json').read_text(encoding='utf-8'),encoding='utf-8')
    issues=[];formatting=[]
    for name in files:
        if not (name.startswith('docs/po_rufas/') and name.endswith('.md')):continue
        text=Path(name).read_text(encoding='utf-8')
        for link in re.findall(r'\]\(([^)]+)\)',text):
            link=link.strip('<>').split('#')[0]
            if not link or '://' in link or link.startswith('mailto:'):continue
            if not (Path(name).parent/link).exists():issues.append(dict(file=name,link=link))
        if '```mermaid' in text or '$$' in text:formatting.append(dict(file=name,mermaid='```mermaid' in text,math='$$' in text))
    (out/'links_documentacao.json').write_text(json.dumps(dict(missing=issues,formatting=formatting),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Identical trees:',result['trees_identical'],'tracked:',len(files),'chapters:',len(chapters),'missing links:',len(issues));print(issues[:10])

if __name__=='__main__':main()
