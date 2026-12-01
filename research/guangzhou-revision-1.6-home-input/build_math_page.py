#!/usr/bin/env python3
"""Builds public/guangzhou-explorer/math.html ("The math and the code").

Code excerpts are located by matching code text (start/end line prefixes) in the
current source files, so the printed line numbers always match the files.
Run from anywhere:  python3 build_math_page.py
"""
import html
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent.parent / 'public' / 'guangzhou-explorer' / 'math.html'
GH = 'https://github.com/TreyModels/atlas-of-education/blob/main/research/guangzhou-revision-1.6-home-input/'
SRC = {f: (HERE / f).read_text().split('\n') for f in ('gz_v5.py', 'sweep.py', 'inequality_indices.py', 'analytic_benchmark.py')}


def find(file, start, end):
    L = SRC[file]
    i = next(k for k, s in enumerate(L) if s.strip().startswith(start))
    j = next(k for k in range(i, len(L)) if L[k].strip().startswith(end))
    return i + 1, j + 1  # 1-based inclusive


def code_block(file, segs):
    rng = [find(file, a, b) for a, b in segs]
    out, prev = [], None
    for (a, b) in rng:
        if prev is not None and a > prev + 1:
            out.append('<span class="gap" aria-hidden="true">\u22ef\n</span>')
        for n in range(a, b + 1):
            out.append('<span class="cl" data-n="%d">%s\n</span>' % (n, html.escape(SRC[file][n - 1], quote=False)))
        prev = b
    label = ', '.join(('%d' % a) if a == b else ('%d\u2013%d' % (a, b)) for a, b in rng)
    first = rng[0]
    head = '<a href="%s%s#L%d-L%d">%s</a> \u00b7 line%s %s' % (GH, file, first[0], rng[-1][1], file, 's' if len(label) > 3 else '', label)
    return head, '<pre tabindex="0" data-file="%s"><code>%s</code></pre>' % (file, ''.join(out))


def tex(s):
    return html.escape(s.replace("\\'", "'"), quote=False)


G, S_, I = 'gz_v5.py', 'sweep.py', 'inequality_indices.py'
E = []


def add(id, title, plain, eqs, syms, file, segs, note=None):
    E.append(dict(id=id, title=title, plain=plain, eqs=eqs, syms=syms, file=file, segs=segs, note=note))


add('M1', 'Where pupils live and how rich their families are',
    'Each pupil belongs to a junior-school zone. Zones differ in wealth, and a family\u2019s wealth is its zone\u2019s wealth plus its own luck. Families without local Guangzhou registration (hukou) start with a wealth shift, and income grows exponentially with wealth.',
    [r'z_j\sim N(0,1),\qquad \ln w_i=\rho\,z_{j(i)}+\sqrt{1-\rho^{2}}\,\epsilon_i+\nu\,(1-h_i),\qquad Y_i=Y_0\,e^{0.7\,\ln w_i}'],
    [(r'z_j', 'wealth of junior-school zone \\(j\\), a standard normal draw'),
     (r'j(i)', 'the zone pupil \\(i\\) lives in, drawn at random'),
     (r'\rho', 'how strongly neighbours resemble each other in wealth', 'SEG'),
     (r'\epsilon_i', 'the family\u2019s own wealth luck, standard normal'),
     (r'h_i', '1 if the pupil has local hukou, 0 otherwise; the non-local share is set by', 'NONHUKOU'),
     (r'\nu', 'wealth shift of non-local families (negative)', 'NH_WEALTH'),
     (r'Y_0', 'median household income', 'MED_INCOME')],
    G, [("J = p['N_JUNIOR']", "income = p['MED_INCOME']")])

add('M2', 'Talent: a little related to wealth',
    'Each pupil has an underlying ability that is only weakly tied to family wealth. A switch decides whether the non-local wealth shift also lowers non-local children\u2019s ability; Revision 2.1 turns that off, so ability does not depend on hukou. The ability rank is used later.',
    [r'\tau_i=a\,\ln w^{\tau}_i+\sqrt{1-a^{2}}\,e_i,\qquad \ln w^{\tau}_i=\ln w_i-(1-\kappa)\,\nu\,(1-h_i),\qquad \mathrm{tr}_i=\frac{\operatorname{rank}(\tau_i)-\tfrac12}{n}'],
    [(r'\tau_i', 'starting ability, standard normal overall', 'tal'),
     (r'a', 'how strongly ability follows wealth', 'TAL_WEALTH'),
     (r'e_i', 'ability luck, standard normal'),
     (r'\kappa', '1 if the non-local wealth shift also applies to ability, 0 if ability ignores it', 'NH_TALENT'),
     (r'\mathrm{tr}_i', 'ability rank between 0 and 1 (share of the cohort below, mid-rank convention)', 'tr'),
     (r'n', 'cohort size')],
    G, [("a = p['TAL_WEALTH']", "tr = (np.argsort")])

add('M3', 'Junior-school teachers',
    'Each junior school has a handful of classes with a teacher quality: partly the zone\u2019s wealth, partly luck. Local pupils are assigned to classes at random. Non-local pupils sit in purchased places with a penalty.',
    [r'q_{jc}=\zeta\,z_j+\sigma_T\,\eta_{jc},\qquad J_i=h_i\,q_{j(i)c(i)}+(1-h_i)\bigl(-\mu+\sigma_T\,\eta_i\bigr)'],
    [(r'q_{jc}', 'quality of teacher \\(c\\) in junior school \\(j\\)'),
     (r'\zeta', 'how much richer zones get better teachers', 'TEACH_ZONE'),
     (r'\sigma_T', 'spread of teacher quality', 'TEACH_SD'),
     (r'\eta', 'standard normal teacher luck'),
     (r'\mu', 'quality penalty for non-local pupils in purchased places', 'MINBAN_PEN'),
     (r'J_i', 'teacher quality pupil \\(i\\) experiences', 'jteach')],
    G, [("# junior teachers", "jteach = np.where")])

add('M4', 'Early tutoring before the zhongkao, and the Double Reduction cut',
    'Richer families are more likely to buy tutoring before the zhongkao. The Double Reduction policy cuts that buying; the cut can fall harder on poorer families. A pupil buys early tutoring with probability (base propensity) \u00d7 (1 \u2212 effective cut), unless blocked. An alternative setting solves for the cut that hits a target reduction in expected take-up (skipped lines).',
    [r'\pi_i=\min\{1,\;2\,s\,\mathrm{wr}_i\},\qquad b_i=\operatorname{clip}_{[0,1]}\!\bigl[\beta\,(1+\gamma\,(1-2\,\mathrm{wr}_i))\bigr],\qquad \Pr(\mathrm{pre}_i=1)=\pi_i\,(1-b_i)\,(1-B_i)'],
    [(r'\mathrm{wr}_i', 'wealth rank between 0 and 1 (richest near 1)', 'wr'),
     (r's', 'share of families buying early tutoring with no policy', 'PRE_SHARE'),
     (r'\beta', 'central effective reduction in early tutoring under the cut', 'BAN_RED'),
     (r'\gamma', 'how much more the cut bites on poorer than richer families (0 = equal)', 'BAN_GRAD'),
     (r'B_i', '1 if the family is blocked from buying (a policy experiment; 0 by default)', 'BLOCK_ABOVE'),
     (r'\mathrm{pre}_i', '1 if the pupil received early tutoring', 'pre')],
    G, [("wr = (np.argsort(np.argsort(logw))", "pre_base = np.clip(p['PRE_SHARE']"), ("pre_p = pre_base", "pre = pre & ~blocked")])

add('M5', 'How much tutoring helps each pupil',
    'Tutoring adds a fixed gain, but the gain can be scaled up for richer pupils and, newly in Revision 2.1, for abler pupils (an ability multiplier). Both pre-gate and post-gate tutoring use the same multiplier. In Revision 2.2 each gain is also stated in standard deviations of the exam score: it is multiplied by the standard deviation of that exam\u2019s score, measured with every tutoring effect removed from the same cohort (the TUT_STD switch).',
    [r'm_i=\bigl[1+\lambda_w\,(2\,\mathrm{wr}_i-1)\bigr]\cdot\bigl[1+\lambda_\tau\,(2\,\mathrm{tr}_i-1)\bigr]'],
    [(r'\lambda_w', 'extra tutoring gain for richer pupils (0 = none)', 'EFF_SLOPE'),
     (r'\lambda_\tau', 'extra tutoring gain for abler pupils (0 = none)', 'TUT_TAL_SLOPE'),
     (r'm_i', 'the multiplier applied to every tutoring gain of pupil \\(i\\)', 'eff_mult')],
    G, [("mult_tal =", "mult_tal ="), ("eff_mult =", "eff_mult =")])

add('M6', 'Skill at 15 and the zhongkao score',
    'Skill at 15 is ability plus a head start. The head start has an \u201cother\u201d part (teachers and early tutoring) and a home part (family wealth), kept separate because they fade at different rates later. The zhongkao score adds exam noise.',
    [r'H^{o}_i=J_i+\phi\,\sigma^{zk}\,m_i\,\mathrm{pre}_i,\qquad H^{h}_i=\eta\,\ln w_i,\qquad S^{15}_i=\tau_i+H^{o}_i+H^{h}_i,\qquad zk_i=S^{15}_i+\sigma\,\varepsilon_i'],
    [(r'H^{o}_i', 'teacher and early-tutoring part of the head start', 'head_other'),
     (r'H^{h}_i', 'home part of the head start', 'head_home'),
     (r'\phi', 'skill gain from early tutoring, in standard deviations of the zhongkao score', 'PRE_EFF'),
     (r'\sigma^{zk}', 'standard deviation of the zhongkao score with tutoring effects removed, the unit of the gain (1 if TUT_STD is off)', 'sd_zk0, TUT_STD'),
     (r'\eta', 'skill gain per unit of family wealth', 'HOME'),
     (r'\sigma', 'size of exam noise', 'NOISE'),
     (r'zk_i', 'zhongkao score', 'zk')],
    G, [("head_home = p['HOME'] * logw", "zk = skill15")])

add('M7', 'Public academic seats and the cap on non-local pupils',
    'Pupils are ranked by zhongkao score. Public academic seats go down the ranking, but non-local pupils may fill at most a fixed share of the seats. The last admitted score is the line; non-local pupils who clear the line but were capped out are \u201cshut out\u201d.',
    [r'N_s=\lfloor A\,n\rfloor,\qquad c_t=\sum_{u\le t}\bigl(1-h_{\sigma(u)}\bigr),\qquad \mathrm{allowed}_t=h_{\sigma(t)}\ \lor\ c_t\le\lfloor \chi\,N_s\rfloor',
     r'\mathrm{public}=\text{first }N_s\text{ allowed pupils in }\sigma,\qquad \ell=\min_{i\in\mathrm{public}}zk_i,\qquad \mathrm{shut}_i=(1-h_i)(1-\mathrm{public}_i)\,\mathbf 1\{zk_i\ge\ell\}'],
    [(r'\sigma', 'pupils sorted from highest to lowest zhongkao score'),
     (r'A', 'academic share of the cohort', 'ACAD'),
     (r'\chi', 'largest share of public academic seats open to non-local pupils', 'QUOTA'),
     (r'c_t', 'running count of non-local pupils met so far')],
    G, [("seats = int(p['ACAD'] * n)", "shut = (~hukou)")])

add('M8', 'The private route and exit',
    'A shut-out non-local pupil can take a private academic place if the family can afford it; otherwise the pupil leaves the academic track. When real school plans are used (the later lines), public seats follow each school\u2019s plan, and private places, filled only to a set share, go to the highest scorers who can pay.',
    [r'\mathrm{private}_i=\mathrm{shut}_i\,\mathbf 1\{C_p<\alpha\,Y_i\},\qquad \mathrm{exit}_i=\mathrm{shut}_i\,(1-\mathrm{private}_i),\qquad \mathrm{acad}_i=\mathrm{public}_i\lor\mathrm{private}_i'],
    [(r'C_p', 'cost of a private place', 'PRIVATE_COST'),
     (r'\alpha', 'largest share of income a family will spend on it', 'AFFORD'),
     (r'Y_i', 'household income, from M1')],
    G, [("private = shut & (p['PRIVATE_COST']", "acad = public")])

add('M9', 'Quota places (zhibiao, \u6307\u6807\u5230\u6821)',
    'Part of the elite seats are reserved as quota places for each junior school, in proportion to its eligible local pupils, and go to its best scorers above a minimum score. Only local pupils are eligible.',
    [r'n_E=\lfloor e\,n\rfloor,\quad Q=\lfloor q\,n_E\rfloor,\quad f=\text{the }(1-f_z)\text{ quantile of }zk,\quad K_j=\operatorname{round}\!\Bigl(Q\,\frac{|E\cap j|}{|E|}\Bigr)',
     r'\mathrm{zhib}=\bigcup_j\ \text{top }K_j\text{ pupils by }zk\text{ among }\{i\in E\cap j:\ zk_i\ge f\},\qquad E=\mathrm{acad}\wedge\{h=1\}'],
    [(r'e', 'elite share of the cohort', 'ELITE'),
     (r'q', 'share of elite seats that are quota places', 'ZHIBIAO'),
     (r'f_z', 'minimum-score rule: only the top this-share of the cohort qualifies', 'ZB_FLOOR'),
     (r'K_j', 'quota places given to junior school \\(j\\)'),
     (r'E', 'eligible pupils: academic and local')],
    G, [("# Simplified 2026 rules", "zhib = elite.copy()")])

add('M10', 'The remaining elite places by open ranking',
    'The rest of the elite seats are filled by score, again with a cap on non-local pupils that counts those already admitted through quota places. Two optional switches (a paid route and a neighbourhood bonus) are zero in Guangzhou runs.',
    [r'\text{rank }i\in\mathrm{acad}\setminus\mathrm{elite}\text{ by }zk_i+\omega\,z_{j(i)};\ \ \text{admit while }\#\text{non-local}\le\lfloor\chi\,n_E\rfloor-\#\text{non-local in quota},\ \text{until }n_E\text{ seats are filled}'],
    [(r'\omega', 'weight on neighbourhood wealth in elite ranking (0 for Guangzhou)', 'ZONE_ADMIT'),
     (r'\chi', 'same non-local cap as M7', 'QUOTA'),
     (r'n_E', 'number of elite seats, from M9')],
    G, [("if p['ELITE_BUY'] > 0:", "elite[rest[ok][:max(")])

add('M11', 'Which high school, and what the school adds',
    'Elite-seat holders fill the first (top) schools in equal blocks by score; other public pupils fill the remaining schools; private pupils fill extra schools. Each school adds a fixed value to skill, twice as much for elite schools.',
    [r'v_i=v_0\cdot\Bigl(2\cdot\mathbf 1\{s(i)<n^{HS}_E\}+\mathbf 1\{n^{HS}_E\le s(i)<N_{HS}\}\Bigr),\qquad v_i=0\ \text{for private schools}'],
    [(r'v_0', 'value added by an ordinary public school', 'SCHOOL_VA'),
     (r's(i)', 'school the pupil attends', 'hs'),
     (r'n^{HS}_E', 'number of elite schools, in proportion to the elite share', 'n_elite_hs'),
     (r'N_{HS}', 'number of public high schools', 'N_HS')],
    G, [("# high schools:", "if private.any(): assign"), ("acad = public | private", "school_va = np.where")])

add('M12', 'Top band, classes and teacher effects in senior 1',
    'Inside each school pupils are ordered by score. The top band (a fixed share of the school) gets a teaching premium and a peer premium; each half is applied in each of the two senior stages. Classes are equal blocks by rank and each has a random teacher effect.',
    [r'\theta_{sc}=\sigma_H\,\eta_{sc},\qquad T^{(1)}_i=\theta_{s(i)c(i)}+\tfrac12\Delta_T\,\mathbf 1\{i\in\mathcal T_s\},\qquad P^{(1)}_i=\tfrac12\Delta_P\,\mathbf 1\{i\in\mathcal T_s\}'],
    [(r'\mathcal T_s', 'top band of school \\(s\\): the best this-share of its pupils, at least one', 'TOP_BAND'),
     (r'\sigma_H', 'spread of senior-high class teacher effects', 'HS_TEACH_SD'),
     (r'\Delta_T', 'total teaching premium for the top band over both stages', 'TOP_TEACH'),
     (r'\Delta_P', 'total peer premium for the top band over both stages', 'PEER'),
     (r'T^{(1)}_i, P^{(1)}_i', 'teaching and peer inputs in senior 1', 'hteach1, peer1')],
    G, [("def band_and_class(score):", "peer1 = band1")])

add('M13', 'Skill in senior 1: home and school gains fade at different rates; home help can continue',
    'Ability keeps growing. Since Revision 2.3, growth can also build on skill already gained: a weight \u03c9 mixes talent and skill at 15 (standardised to the spread of talent) as the base that growth builds on, so a head start can compound instead of fading. The head start itself fades, but its home part may fade at its own rate (slower than teacher and early-tutoring gains). In addition, a share of the faded home advantage can be restored by continuing family help: fully for day pupils, partly for boarders, who are away from home.',
    [r'c_i=\psi\,\delta_h\,H^{h}_i\,\bigl[d_i\,\beta_B+(1-d_i)\bigr]',
     r'z^{15}_i=\bar\tau+\mathrm{sd}(\tau)\,\frac{S^{15}_i-\overline{S^{15}}}{\mathrm{sd}(S^{15})},\qquad S^{16}_i=c_i+\tau_i+g\,\bigl[(1-\omega)\,\tau_i+\omega\,z^{15}_i\bigr]+(1-\delta)\,H^{o}_i+(1-\delta_h)\,H^{h}_i+v_i+T^{(1)}_i+P^{(1)}_i,\qquad \mathrm{obs}_i=S^{16}_i+\sigma\,e^{16}_i'],
    [(r'\delta', 'fade rate of teacher and early-tutoring gains', 'DECAY'),
     (r'\delta_h', 'fade rate of the home part; equals \\(\\delta\\) unless set separately', 'DECAY_HOME'),
     (r'g', 'pace of growth in senior high (swept 0.25 to 0.75 from Revision 2.3)', 'GROW'),
     (r'\omega', 'weight of skill at 15, instead of talent, in what growth builds on (0 = talent only, the Revision 2.2 model)', 'DYN_COMP'),
     (r'z^{15}_i', 'skill at 15 standardised to the mean and spread of talent', 'z15'),
     (r'\psi', 'share of the faded home advantage restored by continuing family input for day pupils', 'HOME_HS'),
     (r'd_i', '1 if the pupil boards (share set by', 'BOARD_SHARE'),
     (r'\beta_B', 'boarders\u2019 continuing home input as a fraction of day pupils\u2019', 'BOARD_HOME'),
     (r'c_i', 'continuing home input', 'home_hs'),
     (r'S^{16}_i', 'true skill in senior 1', 'skill16')],
    G, [("dh = p['DECAY']", "dh = p['DECAY']"), ("# Revision 1.6: boarding status", "obs16 = skill16")],
    note='An inert non-cognitive-skill term (zero weight by default) is also in the code line for skill and is left out of the equation.')

add('M14', 'Re-banding after senior 1',
    'Before senior 2 the schools rebuild their top bands using a blend of the senior-1 performance rank and the original zhongkao rank, keeping each band the same size. Pupils can move into and out of the top band.',
    [r'\tilde c_i=w_r\,\mathrm{rk}(\mathrm{obs}_i)+(1-w_r)\,\mathrm{rk}(zk_i),\qquad T^{(2)}_i,P^{(2)}_i\ \text{as in M12, using bands and classes re-formed on }\tilde c_i'],
    [(r'w_r', 'weight on current performance in the new ranking', 'REBAND_PERF'),
     (r'\mathrm{rk}(\cdot)', 'rank between 0 and 1 across the cohort'),
     (r'T^{(2)}_i, P^{(2)}_i', 'teaching and peer inputs in senior 2', 'hteach2, peer2')],
    G, [("reassign_class = p['REBAND']", "peer2 = band2")])

add('M15', 'Tutoring demand after the gate: wealth, both tails, fear of falling, boarding time',
    'After the gate, tutoring is most likely for pupils near either end of the skill distribution and for richer families. It also rises when the family is richer than the child is able (fear of falling). Day pupils have evenings free, so their term-time demand is three times that of boarders. From Revision 2.3 the flag that sets this is each pupil\u2019s own boarding status, the same one that limits continuing home input (earlier, a global switch). Holidays are open to everyone.',
    [r'\omega_i=\begin{cases}2&\mathrm{sr}_i<0.2\ \text{or}\ \mathrm{sr}_i>0.8\\0.5&\text{otherwise}\end{cases},\qquad t_i=\omega_i\,(0.5+\mathrm{wr}_i),\qquad g_i=\max(\mathrm{wr}_i-\mathrm{sr}_i,0)',
     r'\tilde p^{\,x}_i=\operatorname{clip}_{[0,1]}\!\Bigl[\kappa^x_i\,\frac{t_i}{\bar t}+\iota\,\kappa^x_i\,g_i\Bigr],\qquad \kappa^{term}_i=s_t\,(1\text{ if boarder, }3\text{ if day}),\quad \kappa^{hol}_i=s_h'],
    [(r'\mathrm{sr}_i', 'skill rank among academic pupils, between 0 and 1', 'sr'),
     (r'g_i', 'fear of falling: how far the family\u2019s wealth rank exceeds the child\u2019s skill rank'),
     (r'\iota', 'strength of fear of falling', 'INSURE'),
     (r's_t', 'share of academic pupils tutoring in term time when boarding', 'TERM_SHARE'),
     (r's_h', 'share tutoring in holidays', 'HOL_SHARE'),
     (r'\bar t', 'average of \\(t_i\\) over academic pupils'),
     (r'\tilde p^{\,x}_i', 'base take-up probability for term or holiday')],
    G, [("# post-gate tutoring: both tails", "base_h = np.clip")])

add('M16', 'Peer escalation and who actually buys',
    'A pupil\u2019s take-up rises with the average base take-up of classmates in the senior-2 class: one round, not a fixed point. Policy cuts shrink the probabilities. Each pupil then buys or not by an independent draw.',
    [r'p^{x}_i=\operatorname{clip}_{[0,1]}\!\Bigl[\tilde p^{\,x}_i\Bigl(1+\lambda_d\,\frac{\bar p^{\,x}_{c(i)}}{\kappa^x_i}\Bigr)\Bigr]\,(1-r_x),\qquad \Pr(x_i=1)=p^x_i,\ \ x\in\{\mathrm{term},\mathrm{hol}\}'],
    [(r'\lambda_d', 'strength of peer escalation', 'RHO_DEMAND'),
     (r'\bar p^{\,x}_{c(i)}', 'classmates\u2019 average base take-up'),
     (r'r_x', 'proportional policy cut in term or holiday take-up', 'POST_RED_TERM, POST_RED_HOL')],
    G, [("# peer escalation", "pm_t, pm_h ="), ("p_term = np.where", "hol = a_idx & (u_hol")])

add('M17', 'Full-time tutoring, skill at 18 and the gaokao score',
    'A small group of affordable, weaker academic pupils study full time in an institution, which replaces their school teacher and peer inputs. Everyone else keeps the senior-2 school inputs. Term and holiday tutoring each add a gain scaled by M5, in standard deviations of the gaokao score among academic pupils (Revision 2.2). The gaokao score adds exam noise.',
    [r'S^{18}_i=S^{16}_i+(1-\mathrm{ft}_i)\bigl(T^{(2)}_i+P^{(2)}_i\bigr)+\sigma^{gk}\Bigl[\varphi\,m_i\,\bigl(\mathrm{term}_i+\mathrm{hol}_i\bigr)+\varphi_f\,\mathrm{ft}_i\Bigr],\qquad gk_i=S^{18}_i+\sigma\,\xi_i',
     r'\mathrm{ft}\ \text{drawn at random from }\{\mathrm{acad}_i\wedge C_f<0.5\,Y_i\wedge \mathrm{sr}_i<0.5\},\ \text{in number }\lfloor s_f\,n\rfloor'],
    [(r'\varphi', 'gaokao gain for each tutoring episode (term or holiday), in standard deviations of the gaokao score', 'POST_EFF'),
     (r'\sigma^{gk}', 'standard deviation of the gaokao score among academic pupils with tutoring effects removed, the unit of the gain (1 if TUT_STD is off)', 'sd_gk0, TUT_STD'),
     (r'\varphi_f', 'extra gain from full-time study (zero by default)', 'FT_EFF'),
     (r'C_f', 'annual cost of full-time study', 'FT_COST'),
     (r's_f', 'share of the cohort studying full time', 'FT_SHARE'),
     (r'gk_i', 'gaokao score', 'gk')],
    G, [("# full-time institution route", "gk = skill18")])

add('M18', 'Art-exam and Hong Kong routes',
    'Two small, wealth-weighted groups receive a bonus to their effective score: art-exam candidates (more likely if richer and weaker academically) and Hong Kong, Macau or Taiwan residents drawn from the wealthier pupils. A pupil is in at most one group. From Revision 2.3 the bonuses are in standard deviations of the gaokao score, like the tutoring effects (earlier, in raw model units).',
    [r'W_i=\mathbf 1\{\mathrm{acad}_i\wedge\neg\mathrm{hk}_i\}\;\mathrm{wr}_i^{2}\,(1.5-\mathrm{sr}_i),\qquad gk^{eff}_i=gk_i+\sigma^{gk}\bigl[b_A\,\mathrm{art}_i+b_H\,\mathrm{hk}_i\bigr]'],
    [(r'\mathrm{hk}_i', 'Hong Kong-status route: a random draw from academic pupils above the 70th wealth percentile', 'hkr'),
     (r'\mathrm{art}_i', 'art route: drawn without replacement with probability proportional to \\(W_i\\)', 'art'),
     (r'b_A', 'score bonus of the art route, in standard deviations of the gaokao score', 'ART_BONUS'),
     (r'b_H', 'score bonus of the Hong Kong route, in the same units', 'HK_BONUS'),
     (r'\sigma^{gk}', 'standard deviation of the gaokao score among academic pupils with tutoring effects removed (M17); the bonuses are multiplied by it', 'sd_gk0, ROUTE_STD')],
    G, [("# alternative gates bought", "gk_eff = gk +")])

add('M19', 'University places: a fixed number, awarded by rank',
    'The selective-university gate is a fixed number of places (a tenth of the cohort), given to the academic pupils with the highest effective scores. This is the admission equation: whether a pupil gets a place depends on rank, not on the score alone.',
    [r'\mathrm{uni}_i=\mathrm{acad}_i\ \wedge\ \mathbf 1\{gk^{eff}_i\ge gk^{eff}_{(k)}\},\qquad k=\lfloor 0.10\,n\rfloor,\qquad \sum_i\mathrm{uni}_i=k'],
    [(r'gk^{eff}_{(k)}', 'the \\(k\\)-th highest effective score among academic pupils')],
    G, [("gk_acad = np.where", "uni = gk_acad")])

add('M20', 'Fairness measures S and T: rich-to-poor rates for similar pupils',
    'Among pupils in the top fifth of a score, we compare the university rate of richer local pupils (top 40% of local wealth) with that of poorer local pupils (bottom 40%), inside ten equal bins of that score so they are like-for-like. The ratio uses the zhongkao score for S (same score) and the starting ability for T (same ability). 1 means equal rates.',
    [r'R_x=\frac{\frac1{10}\sum_{b=1}^{10}\Pr(\mathrm{uni}\mid \mathrm{top\ fifth\ of\ }x,\ \text{local},\ \text{richer},\ \text{bin }b)}{\frac1{10}\sum_{b=1}^{10}\Pr(\mathrm{uni}\mid \mathrm{top\ fifth\ of\ }x,\ \text{local},\ \text{poorer},\ \text{bin }b)},\qquad S=R_{zk},\quad T=R_{\tau}'],
    [(r'x', 'the score the groups are matched on: zhongkao score (S) or starting ability (T)'),
     (r'b', 'one of ten equal-sized bins within the top fifth of \\(x\\)'),
     (r'\text{richer, poorer}', 'local wealth at or above the 60th percentile, or at or below the 40th')],
    S_, [("def rates(", "return rate(wealth >= high)")])

add('M21', 'Fairness measure S*: the same score and the same ability',
    'S* matches pupils on both score and ability at once, in a five-by-five grid within the top fifth by score. It averages the rich-to-poor rate across cells, weighting by the number of pupils, and drops cells with fewer than five of either group.',
    [r'S^{*}=\frac{\sum_c\omega_c\,a^{\mathrm{rich}}_c\big/n^{\mathrm{rich}}_c}{\sum_c\omega_c\,a^{\mathrm{poor}}_c\big/n^{\mathrm{poor}}_c},\qquad \omega_c=n^{\mathrm{rich}}_c+n^{\mathrm{poor}}_c'],
    [(r'c', 'a cell: one fifth of score crossed with one fifth of ability'),
     (r'n^{g}_c, a^{g}_c', 'pupils of group \\(g\\) in the cell, and how many of them gain a university place'),
     (r'\omega_c', 'cell weight')],
    S_, [("def joint_ratio(d):", "return ratio, weights.sum()")])

add('M22', 'Fairness floor: chances of high-ability local pupils',
    'The absolute chance of a university place for local pupils among the top 5%, 10% or 20% by ability, split by wealth (poorest or richest 40% or 10%). It shows whether talented poorer pupils are found, without a ratio.',
    [r'F^{(q)}_g=\Pr\bigl(\mathrm{uni}\mid h=1,\ \tau\ge Q_{1-q}(\tau),\ \text{group }g\bigr),\qquad q\in\{5\%,10\%,20\%\}'],
    [(r'Q_{1-q}(\tau)', 'the ability cut-off for the cohort-wide top \\(q\\) share'),
     (r'g', 'poorest 40%, richest 40%, poorest 10% or richest 10% of local wealth')],
    S_, [("def floor_rates(", "return result")])

add('M23', 'Concentration index and merit benchmark: excess concentration',
    'The concentration index measures how far a set of places y leans towards richer families (0 means no link to wealth). Some lean is expected because ability and wealth are weakly related. The merit benchmark gives the same number of places to the highest-ability pupils; excess concentration is the index minus the benchmark. It is the part due to family advantage beyond talent.',
    [r'r_i=\frac{\operatorname{rank}(\ln w_i)-\tfrac12}{n},\qquad C(y)=\frac{2\,\operatorname{Cov}(y,r)}{\bar y},\qquad \mathrm{excess}(y)=C(y)-C(y^{\mathrm{merit}})',
     r'y^{\mathrm{merit}}_i=\mathbf 1\{i\text{ is among the }k\text{ highest in }\tau\},\qquad k=\textstyle\sum_i y_i'],
    [(r'y_i', '1 if the pupil got the place (academic, elite or university)'),
     (r'r_i', 'wealth rank among local pupils, between 0 and 1', 'frac_rank'),
     (r'\bar y', 'share of pupils with a place'),
     (r'y^{\mathrm{merit}}', 'the same number of places awarded by ability alone', 'merit')],
    I, [("def frac_rank", "return c, c / (1 - m)"), ("for o in OUT:", "f'{o}_Cability_{tag}'")])

add('M24', 'When are richer pupils ahead at the same score? An analytic benchmark',
    'A stripped-down linear version of the model, with talent, a family head start, exam noise and two growth terms, gives a formula for when richer pupils are ahead of poorer pupils who have the same zhongkao score. Richer pupils are ahead if what survives of the head start, plus what compounds, outweighs the growth of the talent that a noisy score understates. If the exam were perfectly reliable the condition could never hold. At the same score and the same talent, richer pupils are ahead whenever any head start survives or compounds. The formulas match a linear simulator to within 0.001, and the sign of the first agrees with the full model in 59% of the 735 fitted settings (83% once tutoring, full-time study and the art and Hong Kong routes are removed); every disagreement favours richer pupils more than the formula predicts.',
    [r'\frac{\partial E[S^{18}\mid zk,w]}{\partial w}=h\Bigl[(1-\delta)+\gamma\,(1-\lambda)-(1+g)\,\lambda\Bigr]+\rho\,(1-\lambda)\,(1+g+\gamma)',
     r'\frac{\partial E[S^{18}\mid zk,\tau,w]}{\partial w}=h\,\bigl[(1-\delta)+\gamma\bigr]\ \ge\ 0'],
    [(r'S^{15}=\tau+h\,w,\ zk=S^{15}+\varepsilon', 'skill at 15 is talent plus a family head start \\(h\\,w\\) (\\(w\\) is standardised log wealth); the score adds exam noise'),
     (r'S^{18}=(1+g)\tau+(1-\delta)h\,w+\gamma S^{15}+\eta', 'skill at 18: talent grows at \\(1+g\\), the head start survives at \\(1-\\delta\\), and \\(\\gamma\\) is the weight on skill already gained'),
     (r'\lambda', 'reliability of the score given wealth: the share of the spread of skill at 15 (given wealth) in the spread of the score'),
     (r'\rho', 'slope of talent on wealth (the talent\u2013wealth link, TAL_WEALTH in the model)'),
     (r'\delta,\ g,\ \gamma', 'fade of the head start, talent growth, and compounding; in the full model \\(g=\\)GROW\\((1-\\)DYN_COMP\\()\\) and \\(\\gamma\\) is GROW\\(\\cdot\\)DYN_COMP scaled by the spread of talent over the spread of skill at 15')],
    'analytic_benchmark.py', [("def deriv(h, delta", "return h * ((1 - delta)"), ("def deriv_tau", "return h * ((1 - delta) + gamma)")],
    note='The derivation is in ANALYTIC.md in the research folder, and the check against the full model in analytic_summary.json. This entry is about a benchmark, not a model equation: the simulation never uses it.')


def sym_li(s):
    if len(s) == 2:
        return '<li>\\(%s\\) \u2014 %s</li>' % (tex(s[0]), s[1])
    sym, desc, code = s
    if desc.endswith('(share set by'):
        return '<li>\\(%s\\) \u2014 %s <code>%s</code>)</li>' % (tex(sym), desc, html.escape(code))
    return '<li>\\(%s\\) \u2014 %s (in the code: <code>%s</code>)</li>' % (tex(sym), desc, html.escape(code))


def entry_html(e):
    head, pre = code_block(e['file'], e['segs'])
    eqs = ''.join('<div class="eq-math">\\[%s\\]</div>' % tex(q) for q in e['eqs'])
    syms = ''.join(sym_li(s) for s in e['syms'])
    note = '<p class="small">%s</p>' % e['note'] if e['note'] else ''
    return ('<article class="eq" id="%s"><h3><span class="num">%s</span> %s</h3><p>%s</p>'
            '<div class="eq-grid"><div class="eq-col">%s<h4>Where each symbol comes from</h4><ul class="syms">%s</ul>%s</div>'
            '<div class="code-col"><p class="code-head">%s</p>%s</div></div></article>'
            % (e['id'].lower(), e['id'], html.escape(e['title'], quote=False), e['plain'], eqs, syms, note, head, pre))


def tbl(cols, rows, cls=''):
    h = ''.join('<th scope="col">%s</th>' % c for c in cols)
    b = ''.join('<tr>%s</tr>' % ''.join('<td data-label="%s">%s</td>' % (html.escape(cols[i]), c) for i, c in enumerate(r)) for r in rows)
    return '<div class="tablewrap"><table class="cards %s"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (cls, h, b)


def m(s):
    return '\\(%s\\)' % tex(s)


A_ROWS = [
    ['10', 'Standardized achievement', m(r'Z_i=\frac{\mathrm{Score}_i-\mu}{\sigma}'),
     'Ability is drawn standard normal and every effect is in standard-deviation units; ranks are used for cut-offs.', 'As specified (M2, M6).'],
    ['12', 'Household education budget constraint', m(r'C+p_sS+p_tT+X=Y'),
     'A hard affordability cap: a private place or full-time study must cost less than a set share of income.', 'Special case: the budget is a threshold, not a trade-off, with no saving (M8, M17).'],
    ['26', 'General education production function', m(r'A_i=f(S_i,F_i,P_i,\theta_i)'),
     'Skill = ability + home head start + teachers and school + top-band peer premium, added together.', 'Special case: additive and linear (M6, M13, M17).'],
    ['27', 'Cumulative family and school inputs', m(r'A_{it}=f(S_i^t,F_i^t,\theta_i)'),
     'Three stages: skill at 15, senior 1, and senior 2 / gaokao, each with its own inputs.', 'As specified.'],
    ['29, 73', 'Marginal productivity of tutoring; positive sign', m(r'MP_T=\partial A/\partial T>0'),
     'Each tutoring episode adds a fixed positive gain, scaled by the pupil\u2019s multiplier (M5).', 'Sign imposed. Its effect on admission is a different matter: see table (b).'],
    ['33', 'Lagged achievement model', m(r'A_{it}=\rho A_{i,t-1}+X_{it}\'\beta+\varepsilon_{it}'),
     'Ability carries over with coefficient \\(1+g\\) (less where growth builds on skill at 15); the head start carries over with \\((1-\\delta)\\) plus any compounding.', 'Persistence is imposed, not estimated (M13).'],
    ['34, 35', 'Teacher and school fixed effects', m(r'A_{ijt}=X\'\beta+\mu_j+\varepsilon_{ijt}'),
     'Junior class teachers, senior class teachers and school value added are fixed draws, elite schools counting double.', 'Random-effect style (M3, M11, M12).'],
    ['38, 39', 'Dynamic skill technology and self-productivity', m(r'H_{t+1}=f_t(H_t,I_t),\quad \partial H_{t+1}/\partial H_t>0'),
     'Each stage builds on the last; accumulated skill carries forward, and from Revision 2.3 it also feeds later growth (weight DYN_COMP).', 'Linear, same form each stage (M13). The depreciation form differs: see (b).'],
    ['57', 'Whether a student receives tutoring', m(r'D_i=\mathbf 1(T_i>0)'),
     'Take-up is a yes/no draw from a probability that depends on wealth, skill rank, and classmates.', 'M4, M16.'],
    ['79', 'Peer effects in tutoring demand', m(r'T_i=\alpha+\rho\bar T_{-i}+X_i\'\beta+\varepsilon_i'),
     'A pupil\u2019s probability rises with classmates\u2019 average base take-up.', 'Special case: one round, no fixed point (M16).'],
    ['145', 'Average treatment effect', m(r'\mathrm{ATE}=E[Y(1)-Y(0)]'),
     'Each setting is rerun on the same cohort with tutoring effects set to zero; the paired difference is the tutoring effect (median extra rich\u2013poor gap in the fitted settings: 2.4 percentage points).', 'Exact counterfactual, because the same random draws are reused.'],
    ['181', 'Intergenerational human capital transmission', m(r'H_{child}=f(H_{parents},S_{child},I_{child})'),
     'Parental wealth raises the child\u2019s ability (a little) and head start; there is one generation and no feedback.', 'M2, M6.'],
]

B_ROWS = [
    ['20', 'Human capital with one depreciation rate', m(r'H_{t+1}=(1-\delta)H_t+I_t'),
     m(r'S^{16}=\tau+g[(1-\omega)\tau+\omega z^{15}]+(1-\delta)H^{o}+(1-\delta_h)H^{h}+c'),
     'School and early-tutoring gains fade at \\(\\delta\\); the home advantage at its own rate \\(\\delta_h\\le\\delta\\). Where home fades more slowly, the \u201csame score\u201d ratio S rises by a median 0.025 and the rich\u2013poor gap in the university rate widens by about 1.2 points (S rises in 94.2% of the 735 fitted settings). A single rate hides this.'],
    ['71, 73, 74', 'Tutoring raises achievement: \\(A=f(S,T,F,\\theta)\\), \\(\\partial A/\\partial T>0\\)', m(r'A_i=\alpha+\beta T_i+X_i\'\gamma+\varepsilon_i'),
     m(r'\mathrm{uni}_i=\mathrm{acad}_i\wedge\mathbf 1\{gk^{eff}_i\ge gk^{eff}_{(k)}\},\ \sum_i\mathrm{uni}_i=k'),
     'Admission is a fixed number of places awarded by rank, so tutoring\u2019s effect on admission is displacement: one pupil\u2019s gain is another\u2019s loss. Tutoring explains a modest part of the rich\u2013poor gap in the fitted settings: a median 8.9% (about 2.4 points).'],
    ['36', 'Linear-in-means peer effects', m(r'A_i=\alpha+\beta X_i+\gamma\bar A_{-i}+\varepsilon_i'),
     m(r'T^{(1)}_i+P^{(1)}_i=\tfrac12(\Delta_T+\Delta_P)\,\mathbf 1\{i\in\mathcal T_s\}'),
     'In a selective system the benefit comes from membership of the top band, a rank position, not from the class average; re-banding in senior 2 lets pupils move in and out, so the premium follows rank changes.'],
    ['58 (related: 79)', 'Logit model of tutoring participation', m(r'P(D_i=1\mid X_i)=\Lambda(X_i\'\beta)'),
     m(r'\tilde p_i=\operatorname{clip}[\kappa_i t_i/\bar t+\iota\kappa_i g_i],\ \ p_i=\operatorname{clip}[\tilde p_i(1+\lambda_d\bar p_c/\kappa_i)]'),
     'Demand is U-shaped in ability (both tails), rises when the family is richer than the child is able (fear of falling), escalates with classmates, and is limited by boarding time (day pupils three times as much in term). The fitted settings reproduce the observed take-up targets (median post-gate share 33%).'],
    ['129', 'Socioeconomic achievement gap', m(r'\mathrm{Gap}_{SES}=E(A\mid\mathrm{High})-E(A\mid\mathrm{Low})'),
     m(r'S=R_{zk},\quad S^{*},\quad T=R_{\tau}\ \ (\text{M20, M21})'),
     'A raw gap hides what is being compared. We report rich-to-poor admission ratios at the same score (S), same score and ability (S*), and same ability (T). In the fitted settings the medians are 1.05, 1.37 and 1.73. At the same score richer pupils are ahead in 64.5% of settings and behind in the rest, depending on whether early advantages fade (S about 0.98) or compound (S about 1.11); at the same score and ability, and at the same ability, they are clearly ahead in every setting.'],
    ['131', 'Concentration index', m(r'C=\frac{2\operatorname{Cov}(T_i,R_i)}{\bar T}'),
     m(r'\mathrm{excess}(y)=C(y)-C(y^{\mathrm{merit}})'),
     'Some concentration towards the rich is expected because ability and wealth are linked. Excess concentration subtracts the merit benchmark: 0.16 at the university gate (median; the index itself is 0.32 against a benchmark of 0.16), and above zero in all 735 settings.'],
    ['179', 'School seat capacity constraint', m(r'\sum_i x_{is}\le\mathrm{Capacity}_s'),
     m(r'\mathrm{allowed}_t=h_{\sigma(t)}\lor c_t\le\lfloor\chi N_s\rfloor;\ K_j=\operatorname{round}(Q|E\cap j|/|E|)'),
     'Seats are filled by ranking, with a cap on the share open to non-local pupils (hukou) and quota places allocated to junior schools by their eligible pupils. A plain capacity constraint cannot represent who is allowed to fill a seat, so it would miss both the cap and the quota.'],
]

C_ROWS = [
    ['178', 'Residential sorting and school-zone purchase', m(r'U_{ij}=\beta\'X_{ij}-\alpha P_j+\varepsilon_{ij}'),
     'Zone wealth is exogenous here. Rich families cannot buy into zones with strong quota yields, so quota places probably equalise more in the model than they would in practice.'],
    ['81', 'Contest-success admission', m(r'P_i(\mathrm{admission})=\frac{e_i^{\kappa}}{\sum_j e_j^{\kappa}}'),
     'Admission is a deterministic rank threshold. A contest function would give a smooth chance of admission and let effort respond to rivals\u2019 effort, which is the arms-race logic behind tutoring restrictions.'],
    ['82', 'Tutoring choice valued by admission stakes', m(r'\max_{T_i}\bigl[V_iP_i(\mathrm{admission})-P_TT_i\bigr]'),
     'Take-up depends on wealth, skill rank and classmates, not on how close a pupil is to the cut-off or how much a place is worth. Linking demand to the stakes would let a restriction\u2019s effect depend on who is near the line.'],
    ['30, 31, 80', 'Tutoring complementary with school quality or talent', m(r'\frac{\partial^2A}{\partial S\,\partial T}>0'),
     'Revision 2.1 now includes an ability multiplier (M5), which covers the talent side. An interaction with school quality is still missing: a tutored pupil in a weak school gains the same as in an elite school.'],
    ['40', 'Dynamic complementarity', m(r'\frac{\partial^2H_{t+1}}{\partial H_t\,\partial I_t}>0'),
     'The head start fades at a fixed rate regardless of later investment. Revision 2.3 adds a reduced-form version (growth builds on skill at 15 with weight DYN_COMP, M13), but the return to later inputs does not yet depend on early skill, as a cross-partial would require.'],
    ['83', 'Tutoring market equilibrium', m(r'Q^d_T(P_T,Y,\ldots)=Q^s_T(P_T,W,\ldots)'),
     'Prices and supply are fixed. A restriction that shifts price or pushes sales underground changes who can afford tutoring; that needs a supply side.'],
]

PROP = [
    ('Split fade rates for home and school gains', m(r'(1-\delta)H^{o}+(1-\delta_h)H^{h}'), 'M13',
     'Families keep teaching the child at home while school and early-tutoring advantages fade, so one depreciation rate understates how long family advantage lasts.'),
    ('Compounding of early skill, as a reduced-form weight on skill at 15', m(r'g[(1-\omega)\tau+\omega z^{15}]'), 'M13',
     'If senior-high learning builds on skill already gained, a family head start compounds instead of fading, and whether richer pupils are ahead at equal scores depends on it.'),
    ('An analytic condition for fairness at equal score', m(r'(1-\delta)+\gamma(1-\lambda)>(1+g)\lambda'), 'M24',
     'It says which inputs decide the sign of the rich-poor ratio at equal score, and that at equal score and talent richer pupils are ahead whenever any head start survives or compounds.'),
    ('Fixed-seat rank allocation as the admission equation', m(r'\mathrm{uni}_i=\mathbf 1\{gk^{eff}_i\ge gk^{eff}_{(k)}\},\ \sum_i\mathrm{uni}_i=k'), 'M19',
     'When places are fixed, admission depends on rank, so any score gain, including from tutoring, pushes someone else out.'),
    ('Excess concentration', m(r'C(y)-C(y^{\mathrm{merit}})'), 'M23',
     'Selective admission is concentrated among the rich partly because ability and wealth are linked; the benchmark separates that from the advantage beyond talent.'),
    ('Boarding-limited continuing home input', m(r'c_i=\psi\,\delta_h H^{h}_i[d_i\beta_B+(1-d_i)]'), 'M13',
     'Where most pupils board, family help during senior high is limited by time at home, so it should depend on boarding status.'),
    ('Tutoring demand with fear of falling, peer escalation and boarding time limits', m(r'p_i=\operatorname{clip}[\tilde p_i(1+\lambda_d\bar p_c/\kappa_i)]'), 'M15\u2013M16',
     'In a rank contest, families buy tutoring to protect their child\u2019s position, and boarding limits when they can.'),
    ('Hukou-capped allocation with quota places', m(r'c_t\le\lfloor\chi N_s\rfloor;\ K_j\propto|E\cap j|'), 'M7, M9\u2013M10',
     'Where eligibility depends on residence status and seats are assigned to feeder schools, who may fill a seat matters as much as how many seats exist.'),
]

CSS = '''
.math-main{max-width:80rem}
.math-main h2{margin-top:2.2rem}
.eq{margin:1.4rem 0;padding:1rem;border:1px solid var(--rule);border-radius:var(--radius);background:var(--card)}
.eq h3{margin:.1rem 0 .4rem;line-height:1.25}
.eq .num{display:inline-block;min-width:2.6rem;padding:.05rem .4rem;margin-right:.4rem;background:var(--teal-soft);color:var(--teal);border-radius:4px;font-size:.85em;text-align:center}
.eq p{margin:.3rem 0}
.eq h4{margin:.8rem 0 .2rem;font-size:.95rem;color:var(--muted)}
.eq-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:1rem;align-items:start;margin-top:.6rem}
.eq-col,.code-col{min-width:0}
.eq-math{overflow-x:auto;overflow-y:hidden;max-width:100%;padding:.3rem 0;overflow-wrap:anywhere}
.eq-math mjx-container{max-width:100%;overflow-x:auto;overflow-y:hidden}
.syms{margin:.2rem 0 0;padding-left:1.1rem;font-size:.93rem}
.syms li{margin:.15rem 0;overflow-wrap:anywhere}
.small{font-size:.88rem;color:var(--muted)}
.code-head{font-size:.85rem;color:var(--muted);margin:0 0 .3rem;overflow-wrap:anywhere}
.eq pre{margin:0;overflow-x:auto;max-width:100%;background:#f1f6f5;border:1px solid var(--rule);border-radius:6px;padding:.6rem 0;font-size:.76rem;line-height:1.45}
.eq pre code{display:block;width:max-content;min-width:100%;font-family:ui-monospace,Menlo,Consolas,monospace;padding:0 .7rem 0 0;white-space:pre}
.cl::before{content:attr(data-n);display:inline-block;width:3.2em;margin-right:.9em;text-align:right;color:#7a8e91;user-select:none;-webkit-user-select:none}
.gap{color:#7a8e91;padding-left:4.1em}
.tablewrap{margin:1rem 0}
table.cards{border-collapse:collapse;width:100%;font-size:.9rem}
table.cards th,table.cards td{border-top:1px solid var(--rule);padding:.5rem .55rem;text-align:left;vertical-align:top;overflow-wrap:anywhere}
table.cards thead th{background:var(--wash);border-top:0}
table.cards td{max-width:22rem}
table.cards td{overflow-x:auto}
.plist{padding-left:1.1rem}
.plist li{margin:.7rem 0;overflow-wrap:anywhere}
.plist .why{display:block;color:var(--muted)}
.notation{background:var(--wash);border-radius:var(--radius);padding:.7rem 1rem;font-size:.93rem}
@media (max-width:860px){
 .eq-grid{grid-template-columns:minmax(0,1fr)}
 .eq{padding:.8rem .7rem}
 table.cards thead{position:absolute;left:-9999px}
 table.cards,table.cards tbody,table.cards tr,table.cards td{display:block;width:100%;max-width:none}
 table.cards tr{border:1px solid var(--rule);border-radius:6px;margin:.7rem 0;background:var(--card);padding:.2rem 0}
 table.cards td{border:0;padding:.3rem .7rem}
 table.cards td::before{content:attr(data-label);display:block;font-size:.75rem;text-transform:uppercase;letter-spacing:.03em;color:var(--muted)}
}
'''


def page():
    ents = ''.join(entry_html(e) for e in E)
    toc = ''.join('<a href="#%s">%s</a>' % (a, b) for a, b in
                  [('model', 'Model equations'), ('standard', 'Relation to standard equations'), ('proposed', 'Equations we propose'), ('zh', '\u4e2d\u6587\u6458\u8981')])
    props = ''.join('<li><strong>%s</strong> (%s). %s<span class="why">%s</span></li>' % (t, ref, eq, why) for t, eq, ref, why in PROP)
    T = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The math and the code · Atlas of Education</title>
<meta name="description" content="Every equation in the Guangzhou education simulation, in plain words, with the code that implements it and how it relates to standard education-economics equations.">
<link rel="stylesheet" href="style.css">
<style>@@css@@</style>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-mml-chtml.js"></script>
</head>
<body class="methods-page">
<header class="masthead">
  <a class="atlas" href="./">\u2190 Guangzhou Explorer</a>
  <nav class="masthead-links" aria-label="Sections"><a href="#model">Model</a><a href="#standard">Standard equations</a><a href="#zh" lang="zh-Hans">\u4e2d\u6587</a></nav>
</header>
<main class="methods-main math-main">
<article id="en">
  <header class="methods-hero">
    <h1>The math and the code</h1>
    <p class="lead">Each step a simulated pupil goes through, written as an equation, explained in words, and shown next to the code that runs it.</p>
  </header>
  <nav class="methods-nav" aria-label="On this page">@@toc@@</nav>
  <section id="intro">
    <h2>What this page is and how to read it</h2>
    <p>This page is for readers who want to check the simulation behind the <a href="./">Guangzhou Education Explorer</a>. The <a href="methods.html">methods page</a> describes what we ran and why, and the <a href="paper.html">working paper</a> reports the results. Here we set out the model itself, one equation at a time, in the order a pupil meets them: family and talent, junior school, tutoring before the zhongkao, the zhongkao and seat allocation, high school, tutoring after the gate, and the university gate. The last equations are the fairness measures used to report results, and an analytic benchmark that says why those measures behave as they do.</p>
    <p>Each entry has a plain-English title and explanation, the equation, a list saying where each symbol comes from, and the code that implements it, copied word for word with its line numbers. On a wide screen the equation is on the left and the code on the right; on a phone they are stacked. Code names appear only in the symbol lists and the code. The model is in <a href="@@gh@@gz_v5.py">gz_v5.py</a>, the fairness measures in <a href="@@gh@@sweep.py">sweep.py</a> and <a href="@@gh@@inequality_indices.py">inequality_indices.py</a>; line numbers refer to those files in <code>research/guangzhou-revision-1.6-home-input/</code> on <a href="@@gh@@gz_v5.py">GitHub</a>. A \u22ef row in a code block means lines were skipped.</p>
    <p class="notation">Notation: \\(\\operatorname{clip}_{[0,1]}\\) limits a value to between 0 and 1; \\(\\mathrm{rk}\\) and \\(\\operatorname{rank}\\) turn a value into its position in the cohort, between 0 and 1; \\(\\mathbf 1\\{\\cdot\\}\\) is 1 when the statement holds and 0 otherwise; \\(i\\) is one pupil and \\(n\\) the cohort size; \\(h_i\\) is 1 for pupils with local hukou. Inert extras (a non-cognitive skill, public subsidy per pupil) are in the code but left out here.</p>
  </section>
  <section id="model">
    <h2>1. The model, equation by equation</h2>
    @@ents@@
  </section>
  <section id="standard">
    <h2>2. How our system relates to the standard education equations</h2>
    <p>Economists of education have a standard set of equations for achievement, household choice, tutoring and inequality. Some describe our system as they are, or as a special case. Others do not fit a system where a fixed number of seats is awarded by rank, and we use a different equation. A few should describe the system but are not yet in the model. Numbers below are medians over the 735 fitted settings (settings that reproduce observed tutoring take-up and the weight of family wealth in zhongkao scores). The first column is the equation number in our inventory of standard equations.</p>
    <h3>(a) Standard equations that describe this system</h3>
    @@ta@@
    <h3>(b) Where our system needs a different equation</h3>
    @@tb@@
    <h3>(c) Standard equations that should describe this system but are not yet in the model</h3>
    <p>These should be added to the model. None of the results above depend on them, but each could change the size of an effect.</p>
    @@tc@@
  </section>
  <section id="proposed">
    <h2>Equations we propose</h2>
    <p>The equations below are the ones we suggest for anyone modelling a selective, fixed-seat system.</p>
    <ol class="plist">@@props@@</ol>
  </section>
</article>
<article id="zh" lang="zh-Hans">
  <h2>\u4e2d\u6587\u6458\u8981</h2>
  <p>\u672c\u9875\u628a\u5e7f\u5dde\u6559\u80b2\u673a\u4f1a\u6a21\u62df\u4e2d\u7684\u6bcf\u4e00\u4e2a\u6a21\u578b\u65b9\u7a0b\uff0c\u6309\u5b66\u751f\u7ecf\u5386\u7684\u987a\u5e8f\u9010\u4e00\u5217\u51fa\uff1a\u5bb6\u5ead\u8d22\u5bcc\u4e0e\u5929\u8d4b\u3001\u521d\u4e2d\u6559\u5e08\u3001\u4e2d\u8003\u524d\u8865\u4e60\u4e0e\u201c\u53cc\u51cf\u201d\u3001\u4e2d\u8003\u5206\u6570\u4e0e\u540d\u989d\u5206\u914d\uff08\u542b\u975e\u672c\u5730\u6237\u7c4d\u4e0a\u9650\u3001\u6c11\u529e\u8def\u5f84\u548c\u6307\u6807\u5230\u6821\uff09\u3001\u9ad8\u4e2d\u5206\u914d\u4e0e\u5b66\u6821\u589e\u503c\u3001\u524d\u5217\u73ed\u548c\u91cd\u65b0\u5206\u73ed\u3001\u9ad8\u4e00\u6280\u80fd\uff08\u5bb6\u5ead\u4e0e\u5b66\u6821\u4f18\u52bf\u4ee5\u4e0d\u540c\u901f\u5ea6\u6d88\u9000\uff0c\u5e76\u8003\u8651\u4f4f\u6821\u5bf9\u6301\u7eed\u5bb6\u5ead\u6295\u5165\u7684\u9650\u5236\uff09\u3001\u5206\u6570\u7ebf\u540e\u7684\u8865\u4e60\u9700\u6c42\uff08\u8d22\u5bcc\u3001\u4e24\u7aef\u3001\u6015\u843d\u540e\u3001\u540c\u4f34\u5347\u7ea7\u3001\u4f4f\u6821\u65f6\u95f4\uff09\u3001\u5168\u65e5\u5236\u8865\u4e60\u3001\u827a\u672f\u4e0e\u6e2f\u6fb3\u53f0\u8def\u5f84\u3001\u5927\u5b66\u5f55\u53d6\u7ebf\uff0c\u4ee5\u53ca\u516c\u5e73\u6027\u6307\u6807 S\u3001S*\u3001T \u4e0e\u201c\u8d85\u989d\u96c6\u4e2d\u201d\uff08\u96c6\u4e2d\u6307\u6570\u51cf\u53bb\u80fd\u529b\u57fa\u51c6\uff09\u3002\u6bcf\u4e2a\u65b9\u7a0b\u90fd\u6709\u901a\u4fd7\u8bf4\u660e\u3001\u7b26\u53f7\u6765\u6e90\uff0c\u4ee5\u53ca\u9010\u5b57\u6458\u5f55\u7684\u4ee3\u7801\u548c\u884c\u53f7\u3002</p>
  <p>第 2 部分把模型与教育经济学中的标准方程对照：（a）直接适用或作为特例适用的标准方程；（b）标准方程不适用、需要替代的方程，例如家庭与学校优势分开消退、名额固定的排名录取（补习对录取的作用是“挤占”）、超额集中指数；（c）应该加入、但模型尚未包含的方程，如学区购买、竞赛式录取和补习市场均衡。最后列出我们建议采用的八个方程。表中数字为 735 组拟合设定的中位数：同分数比率 S 为 1.05（早期优势消退时约 0.98，累积时约 1.11），补习占贫富差距的 8.9%，重点大学超额集中 0.16（在全部 735 组中均大于 0）。修订版 2.2 起，补习效应以相应考试分数的标准差计量。修订版 2.3 起：高一技能中加入早期技能的累积（动态互补性，M13），住校标记在学期内补习需求与持续家庭投入中保持一致（M15），艺考与港澳台联招加分改以高考分数的标准差计量（M18），并新增解析基准（M24）：它说明分数相同时富裕学生何时领先，并表明分数和能力都相同时，只要还有领先优势保留下来或不断累积，富裕学生就领先。</p>
  <p><a href="./">\u8fd4\u56de\u63a2\u7d22\u5668</a> \u00b7 <a href="methods.html">\u65b9\u6cd5\u9875</a> \u00b7 <a href="paper.html">\u5de5\u4f5c\u8bba\u6587\uff08\u82f1\u6587\uff09</a></p>
</article>
</main>
</body>
</html>
'''
    vals = dict(css=CSS, toc=toc, gh=GH, ents=ents, ta=tbl(['#', 'Standard equation', 'Standard form', 'How our model uses it', 'Note'], A_ROWS),
           tb=tbl(['#', 'Standard equation', 'Standard form', 'Our alternative', 'What the difference means'], B_ROWS),
           tc=tbl(['#', 'Standard equation', 'Standard form', 'Why the model should include it'], C_ROWS), props=props)
    for k, v in vals.items():
        T = T.replace('@@%s@@' % k, v)
    return T


if __name__ == '__main__':
    OUT.write_text(page())
    print('wrote', OUT, len(E), 'model equations')
