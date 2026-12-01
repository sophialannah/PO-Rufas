"""Build four academic slides from the preserved evidence; no simulation is run."""
from pathlib import Path
import shutil
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'apresentacao'
BG='11232F';WHITE='F0F5F8';GREEN='64DEBC';MUTED='B4C8D2'

def main():
    target=OUT/'apresentacao_po_rufas_final.pptx'
    history=OUT/'evidencias/historico_20261201';history.mkdir(parents=True,exist_ok=True)
    if target.exists() and not (history/target.name).exists():shutil.copy2(target,history/target.name)
    pdf=target.with_suffix('.pdf')
    if pdf.exists() and not (history/pdf.name).exists():shutil.copy2(pdf,history/pdf.name)
    assets=OUT/'evidencias/formulas_20261201';assets.mkdir(parents=True,exist_ok=True)
    prs=Presentation();prs.slide_width=Inches(13.333);prs.slide_height=Inches(7.5)
    def box(slide,x,y,w,h,text,size=21,color=WHITE,bold=False):
        tf=slide.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)).text_frame
        tf.word_wrap=True
        tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
        for i,line in enumerate(text.split('\n')):
            p=tf.paragraphs[0] if i==0 else tf.add_paragraph();p.text=line
            p.font.size=Pt(size);p.font.color.rgb=RGBColor.from_string(color);p.font.bold=bold
            p.space_after=Pt(6)
        return tf
    def slide(title,subtitle):
        s=prs.slides.add_slide(prs.slide_layouts[6]);s.background.fill.solid();s.background.fill.fore_color.rgb=RGBColor.from_string(BG)
        box(s,.55,.35,12.2,.6,title,30,GREEN,True);box(s,.6,1.0,12,.5,subtitle,16,MUTED)
        box(s,.6,7.12,12,.25,f'Pesquisa Operacional · PO-RuFaS · 01/12/2026                                       {len(prs.slides)}/4',11,MUTED)
        return s
    def equation(s,name,formula,x,y,w,h):
        fig=plt.figure(figsize=(w,h),dpi=220,facecolor='#'+BG)
        fig.text(.01,.5,formula,fontsize=21,color='#'+WHITE,va='center');fig.savefig(assets/(name+'.png'),facecolor='#'+BG);plt.close(fig)
        s.shapes.add_picture(str(assets/(name+'.png')),Inches(x),Inches(y),width=Inches(w),height=Inches(h))
    s=slide('PO-RuFaS · dietas de menor custo','Otimização aplicada à alimentação de bovinos leiteiros')
    box(s,.65,1.85,5.8,1.35,'RuFaS: simulador de sistemas leiteiros,\ncom animais, alimentação e estoques.',24)
    box(s,.65,3.35,5.8,1.8,'Problema: escolher quantidades de alimentos\nque atendam às exigências nutricionais\ncom menor custo.',24)
    box(s,7.0,1.85,5.5,.55,'NOSSA PROPOSTA',18,GREEN,True)
    box(s,7.0,2.5,5.5,2.65,'LP estático + HiGHS no ciclo diário\nSubstituição funcional do SLSQP\nno cenário NRC validado\n365 dias · exclusivo sem fallback',24)
    box(s,.65,5.65,12,1.0,'Sophia Lannah Beatriz Ferreira de Sousa\nAnderson Alberto da Costa Silva',20,MUTED)
    s=slide('Modelo matemático · Pesquisa Operacional','Estático: coeficientes fixos  |  Dinâmico: aproximações lineares sucessivas')
    equation(s,'objetivo',r'$\min_{x}\ C=\sum_i p_i x_i$',.65,1.65,5.7,.7)
    equation(s,'nutrientes',r'$b_j\leq\sum_i a_{ji}x_i\leq u_j$',.65,2.55,5.7,.7)
    equation(s,'estoque',r'$T x_i\leq S_i,\quad L_i\leq x_i\leq U_i,\quad x_i\geq0$',.65,3.5,6.0,.75)
    box(s,.7,4.55,5.7,1.75,'xᵢ: kg MN/animal/dia · pᵢ: R$/kg MN\naⱼᵢ: oferta por kg MN · bⱼ/uⱼ: metas\nSᵢ: estoque · T: dias · Lᵢ/Uᵢ: inclusão',18)
    box(s,7,1.75,5.6,1.2,'Nutrientes: MS, PB, NEL, FDN,\nfósforo e cálcio absorvíveis NRC.',21)
    box(s,7,3.05,5.6,1.9,'HiGHS resolve cada LP.\nNo dinâmico, atualizamos coeficientes,\nlimitamos o passo e conferimos a dieta\nnas funções originais do RuFaS.',21)
    box(s,7,5.3,5.6,1.25,'SLSQP: otimização não linear local.\nLP local ótimo ≠ ótimo global dinâmico.\nContrato dinâmico: kg MS e UM/kg MS.',18,GREEN)
    s=slide('Integração e demonstração','Um dia estático → ciclo anual real → evidências arquivadas')
    box(s,.65,1.65,5.75,1.85,'ESTÁTICO · animal individual\nExigências fixas → quatro ingredientes\nOtimizar → dieta, custo e avaliação',22)
    box(s,7,1.65,5.7,1.85,'DINÂMICO · 365 dias\nExigências e dietas atualizadas\nConsumo, estoque e custo acumulado',22)
    labels=['RuFaS','Exigências\nnutricionais','HiGHS','Avaliação\nnutricional','Alimentação\ne estoque','Próximo dia']
    for i,t in enumerate(labels):
        x=.65+i*2.1
        shape=s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,Inches(x),Inches(3.9),Inches(1.8),Inches(.85));shape.fill.solid();shape.fill.fore_color.rgb=RGBColor.from_string('204455');shape.line.color.rgb=RGBColor.from_string(GREEN)
        box(s,x+.06,4.0,1.7,.7,t,16,WHITE,True)
        if i<5:box(s,x+1.82,4.12,.3,.4,'→',18,GREEN)
    box(s,.65,5.25,12,1.2,'DEMO: executar o cenário de um dia; carregar o ano já calculado.\nMostrar avaliação, custos, percentual e gráficos — sem reexecutar 365 dias.',22,GREEN)
    s=slide('Resultados · cenário NRC controlado','Preços demonstrativos · 365 dias · evidências reais preservadas')
    rows=[['Indicador','RuFaS controlado','PO-RuFaS exclusivo'],['Dias simulados','365','365'],['Custo alimentar (UM)','2.319,35','2.316,45'],['Leite (kg)','140.223,67','140.223,67'],['Curral-dias adultos aprovados','362','998'],['Chamadas SLSQP','1.002','0'],['Formulações HiGHS','0','1.002']]
    table=s.shapes.add_table(7,3,Inches(.65),Inches(1.65),Inches(8.25),Inches(3.45)).table
    table.columns[0].width=Inches(3.65);table.columns[1].width=Inches(2.3);table.columns[2].width=Inches(2.3)
    for r,row in enumerate(rows):
        for c,value in enumerate(row):
            cell=table.cell(r,c);cell.text=value;cell.fill.solid();cell.fill.fore_color.rgb=RGBColor.from_string('204455' if r==0 else BG)
            for p in cell.text_frame.paragraphs:p.font.size=Pt(16);p.font.color.rgb=RGBColor.from_string(WHITE);p.font.bold=(r==0)
    box(s,9.2,1.8,3.4,1.15,'≈ 0,125%\nmenor custo',29,GREEN,True)
    box(s,9.2,3.2,3.4,1.7,'959 convergentes\n43 viáveis sem convergência\n969 testes aprovados',19)
    box(s,.65,5.45,12,1.3,'Adultos: reprovações SLSQP incluem resíduos numéricos; não equivalem a déficits relevantes.\nBezerros: 252 curral-dias não aprovados por estratégia, em rotina própria.\nSem ótimo global dinâmico ou superioridade econômica universal.',18,MUTED)
    prs.save(target);print(target.relative_to(ROOT))

if __name__=='__main__':main()
