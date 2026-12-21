import json,sys
T={
'en':dict(title='Agent Reasoning Patterns',sub='Structures around the LLM that make it think in steps instead of jumping to a shallow answer.',
 sub2='Pick the simplest one that solves the task.',
 best='Best for',cost='Cost',loop='↺ loop until done',
 p=[('Chain-of-Thought','Think step by step',['Problem','Step 1','Step 2','Answer'],'line','Logic and math, multi-constraint decisions',1,'Low'),
    ('ReAct','Reason + act in a loop',['Thought','Action (tool)','Observation'],'loop','Tasks that need tools or fresh data (RAG Q&A)',2,'Medium'),
    ('Tree-of-Thoughts','Explore many paths',['Problem','A','B','C','best'],'tree','Complex planning, puzzles, games',3,'High'),
    ('Reflexion','Try, critique, retry',['Attempt','Critic','Hint','Retry'],'loop','Iterative improvement, debugging with hints',2.5,'Med–High'),
    ('Sequential thinking','External scratchpad (MCP)',['Thought 1','Thought 2','Revise 1','Branch'],'seq','Long multi-step plans that need revision',2,'Medium')],
 foot1='Reasoning patterns shape how the model thinks; they do not control it.',
 foot2='Start with CoT or ReAct. Add Tree-of-Thoughts, Reflexion or sequential thinking only when you can measure the gain against the extra tokens and latency.'),
'pt':dict(title='Padrões de Raciocínio de Agentes',sub='Estruturas em volta do LLM que o fazem pensar em etapas em vez de pular para uma resposta rasa.',
 sub2='Escolha o mais simples que resolve a tarefa.',
 best='Melhor para',cost='Custo',loop='↺ repete até concluir',
 p=[('Chain-of-Thought','Pensar passo a passo',['Problema','Passo 1','Passo 2','Resposta'],'line','Lógica e matemática, decisões com várias restrições',1,'Baixo'),
    ('ReAct','Raciocinar + agir em loop',['Pensamento','Ação','Observação'],'loop','Tarefas com ferramentas ou dados atuais (RAG)',2,'Médio'),
    ('Tree-of-Thoughts','Explorar vários caminhos',['Problema','A','B','C','melhor'],'tree','Planejamento complexo, quebra-cabeças, jogos',3,'Alto'),
    ('Reflexion','Tentar, criticar, repetir',['Tentativa','Crítico','Dica','Retenta'],'loop','Melhoria iterativa, depuração com dicas',2.5,'Médio–Alto'),
    ('Sequential thinking','Rascunho externo (MCP)',['Pensamento 1','Pensamento 2','Revisa 1','Ramo'],'seq','Planos longos que precisam de revisão',2,'Médio')],
 foot1='Padrões de raciocínio orientam como o modelo pensa; não o controlam.',
 foot2='Comece com CoT ou ReAct. Adicione Tree-of-Thoughts, Reflexion ou sequential thinking só quando puder medir o ganho contra os tokens e a latência extras.')}
COL=['#2563eb','#7c3aed','#0d9488','#db2777','#ea580c']
def diag(kind,n,c,L):
    ch=lambda s,cls='':f'<span class="chip {cls}" style="border-color:{c}">{s}</span>'
    ar='<span class="ar">→</span>'
    if kind=='line': return '<div class="row">'+ar.join(ch(s) for s in n)+'</div>'
    if kind=='loop':
        return '<div class="row">'+ar.join(ch(s) for s in n)+'</div><div class="back" style="color:'+c+'">↺ loop until done</div>'
    if kind=='tree':
        return f'<div class="row">{ch(n[0])}{ar}<span class="col">{ch(n[1])}{ch(n[2]+" ✂","cut")}{ch(n[3])}</span>{ar}{ch("★ "+n[4])}</div>'
    if kind=='seq':
        return '<div class="row">'+ar.join(ch(s,'note' if i>1 else '') for i,s in enumerate(n))+f'{ar}{ch("🗂 MCP")}</div>'
def card(p,i,L):
    name,tag,n,kind,best,cost,costl=p;c=COL[i]
    dots=''.join(f'<i style="background:{c if k<cost else "#e5e7eb"}"></i>' for k in range(3)) if cost!=2.5 else f'<i style="background:{c}"></i><i style="background:{c}"></i><i style="background:linear-gradient(90deg,{c} 50%,#e5e7eb 50%)"></i>'
    loopbox=''
    return f'''<div class="card" style="--c:{c}"><div class="hd"><b>{i+1}. {name}</b><span>{tag}</span></div>
<div class="dg">{diag(kind,n,c,L)}</div>
<div class="ft"><div><small>{L['best']}</small>{best}</div><div class="cost"><small>{L['cost']}</small><span class="dots">{dots}</span> {costl}</div></div></div>'''
lang=sys.argv[1];L=T[lang]
cards=''.join(card(p,i,L) for i,p in enumerate(L['p']))
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box}}body{{margin:0;width:1080px;height:1350px;font-family:"DejaVu Sans",Arial,sans-serif;background:#eef2fb;color:#0f1b3d;padding:34px}}
.t{{background:linear-gradient(90deg,#0b2a6b,#1e3a8a);color:#fff;border-radius:40px;text-align:center;font-size:48px;font-weight:800;padding:18px}}
.s{{text-align:center;font-size:22px;margin:18px 40px 4px}} .s2{{text-align:center;margin:0 auto 22px;background:#e4dcff;border-radius:14px;padding:6px 18px;font-weight:700;font-size:21px;width:max-content}}
.grid{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:20px}}
.card{{background:#fff;border:2px solid var(--c);border-radius:22px;padding:16px 18px;display:flex;flex-direction:column;gap:12px;box-shadow:0 2px 0 rgba(0,0,0,.04)}}
.card:last-child{{grid-column:1/3}}
.hd{{background:color-mix(in srgb,var(--c) 14%,white);border-radius:14px;padding:10px 14px}}.hd b{{display:block;font-size:27px;color:var(--c)}}.hd span{{font-size:18px}}
.dg{{min-height:118px;display:flex;flex-direction:column;justify-content:center;align-items:center;background:color-mix(in srgb,var(--c) 5%,white);border-radius:14px;padding:8px}}
.row{{display:flex;align-items:center;gap:6px;flex-wrap:nowrap}}.col{{display:flex;flex-direction:column;gap:6px}}
.chip{{border:2px solid;border-radius:10px;padding:5px 7px;font-size:15px;background:#fff;white-space:nowrap}}.chip.cut{{opacity:.45;text-decoration:line-through}}.chip.note{{border-style:dashed}}
.ar{{font-size:20px;color:#334}}.back{{font-weight:700;font-size:17px;margin-top:8px}}
.ft{{display:flex;justify-content:space-between;gap:12px;font-size:17px}}.ft small{{display:block;font-weight:700;color:#556;font-size:14px;text-transform:uppercase;letter-spacing:.5px}}
.cost{{white-space:nowrap;text-align:right}}.dots i{{display:inline-block;width:16px;height:16px;border-radius:50%;margin-right:3px;vertical-align:-2px}}
.foot{{margin-top:20px;background:#ece6ff;border:2px solid #c4b5fd;border-radius:20px;padding:16px 22px;display:flex;gap:18px;align-items:center;font-size:19px}}
.foot .i{{flex:none;width:52px;height:52px;border-radius:50%;border:3px solid #6d28d9;color:#6d28d9;font-weight:800;font-size:30px;display:flex;align-items:center;justify-content:center}}
</style></head><body><div class="t">{L['title']}</div><div class="s">{L['sub']}</div><div class="s2">{L['sub2']}</div>
<div class="grid">{cards}</div><div class="foot"><div class="i">i</div><div><b>{L['foot1']}</b><br>{L['foot2']}</div></div></body></html>'''
open(f'out/{lang}.html','w').write(html)
