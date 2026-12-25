r"""Kvalitetslyftet omgång 240: farten heter v före stöten och u efter stöten i Fy1.

De flesta korten skrev redan m₁v₁ + m₂v₂ = (m₁ + m₂)u, men drygt tjugo hade u före och v efter, v' efter eller v både
före och efter. I tre figurer stod det dessutom v vid pilen före stöten, tvärtemot rubriken i facit. 5.90 och 5.121 hade formeln för
föremål som fastnar i varandra fast de handlar om ett kast. Kort där frågan själv ger u som startfart (5.130,
5.293) är oförändrade.

    python -X utf8 tools/fart-fore-och-efter-stot-2026-12-24.py [--skriv]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

FASTNAR = (r'\(m_1u_1+m_2u_2=(m_1+m_2)v\)', r'\(m_1v_1+m_2v_2=(m_1+m_2)u\)')
KORT = {
    '5.6': [(r'\(v_2-v_1=3{,}0\)', r'\(u_2-u_1=3{,}0\)'), (r'efter stöten \(v_1\) och \(v_2\)', r'efter stöten \(u_1\) och \(u_2\)'),
            (r'0{,}50v_1+1{,}5v_2', r'0{,}50u_1+1{,}5u_2'), (r'\frac{0{,}50v_1^2}{2}+\frac{1{,}5v_2^2}{2}', r'\frac{0{,}50u_1^2}{2}+\frac{1{,}5u_2^2}{2}'),
            (r'\(v_2=v_1+3{,}0\)', r'\(u_2=u_1+3{,}0\)'), (r'0{,}50v_1+1{,}5(v_1+3{,}0)', r'0{,}50u_1+1{,}5(u_1+3{,}0)'), (r'2{,}0v_1+4{,}5', r'2{,}0u_1+4{,}5'),
            (r'v_1=\frac{1{,}5-4{,}5}', r'u_1=\frac{1{,}5-4{,}5}'), (r'v_2=-1{,}5+3{,}0', r'u_2=-1{,}5+3{,}0')],
    '5.89': [('vᴮ − vᴬ = 5,0 m/s', r'\(u_B-u_A=5{,}0\) m/s'), (r'\(m_1v_1+m_2v_2=m_1u_1+m_2u_2\)', r'\(m_Av_A+m_Bv_B=m_Au_A+m_Bu_B\)'),
             (r'efter stöten \(v_A\) och \(v_B\)', r'efter stöten \(u_A\) och \(u_B\)'), (r'2{,}0v_A+3{,}0v_B', r'2{,}0u_A+3{,}0u_B'),
             (r'\(v_B=v_A+5{,}0\)', r'\(u_B=u_A+5{,}0\)'), (r'2{,}0v_A+3{,}0(v_A+5{,}0)', r'2{,}0u_A+3{,}0(u_A+5{,}0)'), (r'5{,}0v_A+15', r'5{,}0u_A+15'),
             (r'v_A=\frac{5{,}0-15}', r'u_A=\frac{5{,}0-15}'), (r'v_B=-2{,}0+5{,}0', r'u_B=-2{,}0+5{,}0'),
             ('>v<tspan baseline-shift="sub" font-size="13.78">', '>u<tspan baseline-shift="sub" font-size="13.78">')],
    '5.90': [(r'Rörelsemängden bevaras: \(m_1u_1+m_2u_2=(m_1+m_2)v\), från vila', r'Rörelsemängden bevaras och är noll från början: \(0=m_1u_1+m_2u_2\)'),
             (r'0=m_pv_p+m_bv_b', r'0=m_pu_p+m_bu_b'), (r'v_p=-\frac', r'u_p=-\frac')],
    '5.99': [FASTNAR, (r'\dfrac{mu^2}{2}=', r'\dfrac{mv_1^2}{2}='), (r'\[u=0{,}12', r'\[v_1=0{,}12'), (r'\[v=\frac{0{,}80\cdot2{,}1213}', r'\[u=\frac{0{,}80\cdot2{,}1213}')],
    '5.101': [FASTNAR, (r'\[u=\sqrt{2\cdot9{,}82\cdot0{,}80}', r'\[v=\sqrt{2\cdot9{,}82\cdot0{,}80}'), (r'\[v=\frac{2{,}0\cdot3{,}964}', r'\[u=\frac{2{,}0\cdot3{,}964}'),
              (r'\frac{v^2}{2gs}', r'\frac{u^2}{2gs}')],
    '5.103': [FASTNAR, (r'v=\frac{mu}{m+M}', r'u=\frac{mv}{m+M}'), (r'\frac{(m+M)v^2}{mu^2}', r'\frac{(m+M)u^2}{mv^2}'), (r'\(v=\sqrt{2gh}\), efter stöten', r'\(u=\sqrt{2gh}\), efter stöten'),
              (r'\[v=\sqrt{2\cdot9{,}82\cdot0{,}18}', r'\[u=\sqrt{2\cdot9{,}82\cdot0{,}18}'), (r'lös ut \(u\)', r'lös ut \(v\)'), (r'\[u=\frac{2{,}012}', r'\[v=\frac{2{,}012}')],
    '5.104': [FASTNAR, (r'v=\frac{mu}{m+M}', r'u=\frac{mv}{m+M}'), (r'\frac{(m+M)v^2}{mu^2}', r'\frac{(m+M)u^2}{mv^2}')],
    '5.116': [FASTNAR, (r'\[u=\sqrt{\frac{2(', r'\[v=\sqrt{\frac{2('), (r'\[v=\frac{1{,}80\cdot2{,}365}', r'\[u=\frac{1{,}80\cdot2{,}365}')],
    '5.118': [FASTNAR, (r'\[v=\frac{40\,000', r'\[u=\frac{40\,000')],
    '5.119': [FASTNAR, (r'(200+120)v\ \Rightarrow\ v=', r'(200+120)u\ \Rightarrow\ u=')],
    '5.121': [(r'Rörelsemängden bevaras: \(m_1u_1+m_2u_2=(m_1+m_2)v\), från vila', r'Rörelsemängden bevaras i kastet: \(0=m_1u_1+m_2u_2\), och i fångsten: \(m_1v_1=(m_1+m_2)u\)'),
              (r'0=60v_A+', r'0=60u_A+'), (r'\Rightarrow\ v_A=', r'\Rightarrow\ u_A='), (r'77v_B\ \Rightarrow\ v_B', r'77u_B\ \Rightarrow\ u_B')],
    '5.129': [FASTNAR, (r'\[v=\frac{4{,}0\cdot3{,}0}', r'\[u=\frac{4{,}0\cdot3{,}0}')],
    '5.134': [FASTNAR, (r'3{,}2V\ \Rightarrow\ V=', r'3{,}2u\ \Rightarrow\ u=')],
    '5.163': [(r'=(m_1+m_2)v\)', r'=(m_1+m_2)u\)'), (r'17\,400v', r'17\,400u'), (r'Lös ut \(v\)', r'Lös ut \(u\)'), (r'\[v=\frac{14\,600}', r'\[u=\frac{14\,600}')],
    '5.169': [(r'Rörelsemängden bevaras: \(m_1u_1+m_2u_2=(m_1+m_2)v\), allt på en gång', r'Rörelsemängden bevaras och är noll från början: \(0=m_1v_1+m_2v_2\), allt på en gång')],
    '5.174': [FASTNAR, (r'\[v_{\text{oel}}=', r'\[u_{\text{oel}}='), (r'v_A=\dfrac{m_A-m_B}{m_A+m_B}u,\ v_B=\dfrac{2m_A}{m_A+m_B}u', r'u_A=\dfrac{m_A-m_B}{m_A+m_B}v,\ u_B=\dfrac{2m_A}{m_A+m_B}v'),
              (r'\[v_A\approx', r'\[u_A\approx'), (r'\quad v_B\approx', r'\quad u_B\approx'),
              (r'\dfrac{v_{B,\text{el}}}{v_{\text{oel}}}=\dfrac{2m_Au/(m_A+m_B)}{m_Au/(m_A+m_B)}', r'\dfrac{u_{B,\text{el}}}{u_{\text{oel}}}=\dfrac{2m_Av/(m_A+m_B)}{m_Av/(m_A+m_B)}')],
    '5.737': [(r'\[v_1+v_2=', r'\[u_1+u_2='), (r'55\,v_1=80\,v_2', r'55\,u_1=80\,u_2'), (r'Lös ut \(v_1\)', r'Lös ut \(u_1\)'), (r'\[v_1=3{,}0', r'\[u_1=3{,}0')],
    '5.825': [(r'=(m_1+m_2)v\)', r'=(m_1+m_2)u\)'), (r'\[v=\dfrac{0{,}20', r'\[u=\dfrac{0{,}20')],
    '5.840': [("v_1'", 'u_1'), ("v_2'", 'u_2')],
    '5.841': [("v'", 'u')],
    '5.844': [("v'", 'u')],
    '5.846': [("v'", 'u')],
    '5.847': [("v'", 'u')],
    '9.49': [('Eₖ = p²/(2m)', r'\(E_k=\dfrac{p^2}{2m}\)')],
}

if __name__ == '__main__':
    k = Kortbyte('fy1')
    for id_, par in KORT.items():
        q = k.kopia(id_)
        ersatt(q, par)
        k.byt(q)
    k.spara('--skriv' in sys.argv)
