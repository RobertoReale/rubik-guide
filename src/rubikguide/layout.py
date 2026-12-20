"""HTML layout of the guide (A4 pages).  All visible text comes from the
language module (i18n/it.py, i18n/en.py); all pictures come from examples.py."""
from __future__ import annotations

from . import cube as C
from . import svg as V
from .cube import SOLVED, SEXY, EDGE_RIGHT, EDGE_LEFT, YELLOW_CROSS, YELLOW_EDGES, YELLOW_CORNERS, repeat
from .examples import Examples

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
body { margin: 0; font-family: Inter, 'Helvetica Neue', Arial, sans-serif; color: #1d1f24; font-size: 10.4pt; line-height: 1.42; }
.page { width: 210mm; height: 297mm; padding: 13mm 15mm 12mm; position: relative; page-break-after: always; overflow: hidden; }
.page:last-child { page-break-after: auto; }
h1 { font-size: 21pt; margin: 0 0 1mm; letter-spacing: -0.3px; }
h2 { font-size: 15pt; margin: 0 0 2.5mm; display: flex; align-items: center; gap: 3mm; }
h2 .num { background: #1546d6; color: #fff; border-radius: 50%; width: 9mm; height: 9mm; display: inline-flex; align-items: center; justify-content: center; font-size: 12pt; }
h3 { font-size: 11.2pt; margin: 3.5mm 0 1.5mm; color: #1546d6; }
p { margin: 0 0 2mm; }
.goal { color: #555; margin-bottom: 3mm; font-size: 10pt; }
.card { border: 1px solid #e1e4ea; border-radius: 3mm; padding: 3mm 4mm; margin-bottom: 3mm; break-inside: avoid; }
.warn { background: #fff4f2; border: 1px solid #ffc9bf; border-radius: 3mm; padding: 2.6mm 4mm; margin: 2mm 0 3mm; break-inside: avoid; }
.warn b.t { color: #c0391b; }
.tip { background: #f1f6ff; border: 1px solid #cddcff; border-radius: 3mm; padding: 2.6mm 4mm; margin: 2mm 0 3mm; }
.alg { font-family: 'DejaVu Sans Mono', monospace; background: #eef2ff; border-radius: 1.5mm; padding: 0.6mm 2mm; white-space: nowrap; font-size: 10.2pt; }
.alg b { color: #1546d6; font-weight: 700; margin: 0 0.4mm; }
.flow { display: flex; align-items: center; justify-content: center; gap: 2mm; margin: 2mm 0; flex-wrap: nowrap; }
.flow .arr { text-align: center; color: #333; min-width: 16mm; }
.flow .arr .lab { font-size: 8.2pt; color: #1546d6; font-weight: 700; max-width: 30mm; line-height: 1.2; }
.flow .arr .ar { font-size: 16pt; line-height: 1; }
.flow.tight { gap: 0.6mm; margin: 3mm 0; }
.flow.tight .arr { min-width: 11mm; }
.flow.tight .arr .lab { font-size: 7.6pt; max-width: 22mm; }
figure { margin: 0; text-align: center; }
figcaption { font-size: 8.4pt; color: #555; margin-top: 0.8mm; line-height: 1.25; }
.moves { display: flex; flex-wrap: wrap; gap: 1.6mm; margin: 1.5mm 0 1mm; }
.mv { position: relative; }
.mv .n { position: absolute; top: -1mm; left: -1mm; background: #1d1f24; color: #fff; font-size: 6.5pt; border-radius: 50%; width: 4mm; height: 4mm; display: flex; align-items: center; justify-content: center; }
.foot { position: absolute; bottom: 6mm; left: 15mm; right: 15mm; font-size: 8pt; color: #888; display: flex; justify-content: space-between; border-top: 1px solid #eee; padding-top: 1.5mm; }
.grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 3mm; }
.grid3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 3mm; }
.row { display: flex; gap: 4mm; align-items: center; }
table { border-collapse: collapse; width: 100%; font-size: 9pt; }
td, th { border-bottom: 1px solid #e6e8ec; padding: 1.4mm 1.5mm; text-align: left; vertical-align: top; }
th { background: #f5f6f8; font-weight: 700; }
ul { margin: 0 0 2mm; padding-left: 5mm; } li { margin-bottom: 0.8mm; }
.cover { display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; height: 100%; }
.small { font-size: 8.8pt; color: #555; }
.tag { display: inline-block; background: #1d1f24; color: #fff; border-radius: 1.5mm; padding: 0.3mm 1.8mm; font-size: 8pt; font-weight: 700; }
.trouble td:first-child { width: 33%; }
"""

U_LAYER_EDGES = [(0, 1, 1), (1, 1, 0), (0, 1, -1), (-1, 1, 0)]


def _is_center(s):
    return sum(abs(v) for v in s[0]) == 1


def _is_edge(p):
    return sum(abs(v) for v in p) == 2


def pretty(moves: str) -> str:
    return moves.replace("'", '′')


def alg_html(moves: str) -> str:
    return '<span class="alg">' + ' '.join(f'<b>{pretty(m)}</b>' for m in moves.split()) + '</span>'


def move_label(moves: str) -> str:
    """Compact label for an arrow: '(R U R′ U′) × 4', 'D′', 'D′ × 2'."""
    toks = moves.split()
    for unit in (SEXY, "D'", 'D', 'U', "U'"):
        k = len(unit.split())
        n = len(toks) // k if toks else 0
        if n and moves == repeat(unit, n):
            if n == 1:
                return pretty(unit)
            return (f'({pretty(unit)})' if k > 1 else pretty(unit)) + f' × {n}'
    return pretty(moves)


def moves_row(moves: str, width=58) -> str:
    cells = [f'<div class="mv"><span class="n">{i + 1}</span>{V.move_box(m, width)}</div>' for i, m in enumerate(moves.split())]
    return '<div class="moves" data-moves="' + moves + '">' + ''.join(cells) + '</div>'


def cap(svg: str, text: str) -> str:
    return f'<figure>{svg}<figcaption>{text}</figcaption></figure>'


def arrow(label: str, moves: str = '') -> tuple:
    return ('arrow', label, moves)


def flow(*items, tight=False) -> str:
    out = [f'<div class="flow{" tight" if tight else ""}" data-flow="1">']
    for it in items:
        if isinstance(it, tuple):
            out.append(f'<div class="arr" data-moves="{it[2]}"><div class="lab">{it[1]}</div><div class="ar">⟶</div></div>')
        else:
            out.append(f'<div class="fig">{it}</div>')
    out.append('</div>')
    return ''.join(out)


def render(ex: Examples, T: dict, author: str, date: str) -> str:
    F = T['front']
    st = ex.states
    pages = []

    def page(body: str, foot: bool = True) -> None:
        n = len(pages) + 1
        f = f'<div class="foot"><span>{T["footer"]} · {author}</span><span>{n}</span></div>' if foot else ''
        pages.append(f'<div class="page">{body}{f}</div>')

    def top(state, keep=None, **kw):
        return V.top(V.show(state, keep), front_label=F, **kw)

    def iso(state, keep=None, **kw):
        return V.iso(V.show(state, keep), **kw)

    piece_hl = lambda p: [s for s in C.STICKERS if s[0] == p]

    # ------------------------------------------------------------------ cover
    steps = ''.join(f'<li>{s}</li>' for s in T['steps'])
    page(f'''
<div class="cover">
  <div class="tag">{T["cover_tag"]}</div>
  <h1 style="font-size:32pt;margin-top:6mm">{T["title"]}</h1>
  <div style="font-size:16pt;color:#1546d6;font-weight:700;margin-bottom:10mm">{T["subtitle"]}</div>
  {iso(SOLVED, width=250, fid='cover')}
  <div style="margin-top:10mm;font-size:13pt">{T["by"]} <b>{author}</b></div>
  {f'<div class="small" style="margin-top:2mm">{date}</div>' if date else ''}
  <div class="card" style="margin-top:12mm;text-align:left;width:150mm">
    <b>{T["steps_title"]}</b>
    <ol style="margin:1.5mm 0 0;padding-left:6mm;columns:2;column-gap:10mm">{steps}</ol>
    <div class="small" style="margin-top:2mm">{T["cover_note"]}</div>
  </div>
</div>''', foot=False)

    # ------------------------------------------------------------------ 0 notation
    page(f'''
<h2><span class="num">0</span>{T["n_title"]}</h2>
<div class="row" style="align-items:flex-start">
  <div style="flex:1">
    <h3 style="margin-top:0">{T["n_pieces_h"]}</h3>
    <p>{T["n_pieces_1"]}</p>
    <p>{T["n_pieces_2"]}</p>
    <h3>{T["n_hold_h"]}</h3>
    <p>{T["n_hold"]}</p>
  </div>
  <div style="display:flex;gap:4mm;align-items:center">{cap(V.anatomy(T["anatomy"], 115), T["n_anatomy_cap"])}{cap(iso(SOLVED, width=125, fid='notation'), T["n_iso_cap"])}</div>
</div>
<h3>{T["n_moves_h"]}</h3>
<p>{T["n_moves_1"]}</p>
<p>{T["n_moves_2"]}</p>
{moves_row("R R' L L' U U' D D' F F' U2 D2", width=46)}
<div class="row" style="margin-top:2mm">
  <div class="tip" style="flex:1;margin:0">{T["n_LD_tip"]}</div>
  {cap(iso(st['after_R'], width=120, fid='after_R'), T["n_afterR_cap"])}
</div>
<h3>{T["n_conv_h"]}</h3>
<div class="grid2">
  <div class="card"><b>Sexy Move</b> = {alg_html(SEXY)}<br><span class="small">{T["n_sexy"]}</span></div>
  <div class="card">{T["n_topview"]}</div>
</div>
<div class="warn">{T["n_layer_vs_cube"]}</div>
''')

    # ------------------------------------------------------------------ 1 white cross
    keep_daisy = lambda s, c: _is_center(s) or c == 'D' or (_is_edge(s[0]) and 'D' in C.piece(cur['s'], s[0]))
    cur = {'s': st['daisy0']}
    d0 = iso(st['daisy0'], keep_daisy, width=130, highlight=piece_hl((0, 1, 1)), fid='daisy0')
    cur['s'] = st['daisy1']
    d1 = iso(st['daisy1'], keep_daisy, width=130, highlight=piece_hl((0, 1, 1)), fid='daisy1')
    cur['s'] = st['daisy2']
    d2 = iso(st['daisy2'], keep_daisy, width=130, highlight=[((0, -1, 1), (0, 0, 1))], fid='daisy2')
    cross_keep = lambda s, c: _is_center(s) or (s[0][1] == -1 and _is_edge(s[0]))
    page(f'''
<h2><span class="num">1</span>{T["s1_title"]}</h2>
<p class="goal">{T["s1_goal"]}</p>
<h3>{T["s1_a_h"]}</h3>
<div class="row">
  <div style="flex:1"><p>{T["s1_a"]}</p><p class="small">{T["grey_note"]}</p></div>
  {cap(top(st['daisy0'], lambda s, c: _is_center(s) or c == 'D', width=118, fid='daisy_top'), T["s1_daisy_cap"])}
</div>
<h3>{T["s1_b_h"]}</h3>
<p>{T["s1_b"]}</p>
{flow(cap(d0, T["s1_d0"]), arrow(pretty(ex.moves['daisy_turn']), ex.moves['daisy_turn']), cap(d1, T["s1_d1"]), arrow('F2', 'F2'), cap(d2, T["s1_d2"]))}
<h3>{T["s1_c_h"]}</h3>
<div class="row">
  {cap(iso(SOLVED, cross_keep, view=(1, -1, 1), width=140, fid='cross_bottom'), T["s1_cross_cap"])}
  <div style="flex:1"><p>{T["s1_c"]}</p><div class="tip">{T["s1_tip"]}</div></div>
</div>
''')

    # ------------------------------------------------------------------ 2 white corners
    keep_c = lambda s, c: _is_center(s) or (s[0][1] == -1 and _is_edge(s[0])) or C.piece(cur['s'], s[0]) == {'D', 'F', 'R'}
    cards = []
    for white, k, state in ex.data['corner_cases']:
        cur['s'] = state
        fig = iso(state, keep_c, width=120, highlight=piece_hl((1, 1, 1)), fid=f'corner_{white}')
        cards.append(f'<div class="card" style="text-align:center;padding:2mm">{fig}<div style="margin-top:1mm">{T["white_dir"][white]}</div>'
                     f'<div style="font-weight:800;color:#1546d6;font-size:12pt">{k} Sexy Move</div></div>')
    cur['s'] = SOLVED
    done = iso(SOLVED, keep_c, width=120, highlight=piece_hl((1, -1, 1)), fid='corner_done')
    cur['s'] = st['stuck0']
    s0 = iso(st['stuck0'], keep_c, width=115, highlight=piece_hl((1, -1, 1)), fid='stuck0')
    cur['s'] = st['stuck1']
    s1 = iso(st['stuck1'], keep_c, width=115, highlight=piece_hl((1, 1, 1)), fid='stuck1')
    page(f'''
<h2><span class="num">2</span>{T["s2_title"]}</h2>
<p class="goal">{T["s2_goal"]}</p>
<p>{T["s2_steps"]}</p>
{moves_row(SEXY, width=56)}
<h3>{T["s2_count_h"]}</h3>
<div class="grid3">{''.join(cards)}</div>
<div class="row">{cap(done, T["s2_done_cap"])}<div style="flex:1" class="small">{T["s2_note"]}</div></div>
<div class="warn">{T["s2_stuck"]}</div>
{flow(cap(s0, T["s2_s0"]), arrow(pretty(SEXY), SEXY), cap(s1, T["s2_s1"]))}
''')

    # ------------------------------------------------------------------ 3 second layer
    def f2l_keep(target):
        return lambda s, c: s[0][1] <= 0 or _is_center(s) or C.piece(cur['s'], s[0]) == set(target)
    cur['s'] = st['edge_right']
    r0 = iso(st['edge_right'], f2l_keep('FR'), width=125, highlight=piece_hl((0, 1, 1)), fid='edge_right0')
    cur['s'] = SOLVED
    r1 = iso(SOLVED, f2l_keep('FR'), width=125, highlight=piece_hl((1, 0, 1)), fid='edge_right1')
    cur['s'] = st['edge_left']
    l0 = iso(st['edge_left'], f2l_keep('FL'), view=(-1, 1, 1), width=125, highlight=piece_hl((0, 1, 1)), fid='edge_left0')
    cur['s'] = SOLVED
    l1 = iso(SOLVED, f2l_keep('FL'), view=(-1, 1, 1), width=125, highlight=piece_hl((-1, 0, 1)), fid='edge_left1')
    page(f'''
<h2><span class="num">3</span>{T["s3_title"]}</h2>
<p class="goal">{T["s3_goal"]}</p>
<p>{T["s3_steps"]}</p>
<div class="card">
  <b>{T["s3_right"]}</b> · {alg_html(EDGE_RIGHT)}
  {flow(cap(r0, T["s3_r0"]), arrow(T["s3_right_alg"], EDGE_RIGHT), cap(r1, T["s3_done"]))}
  {moves_row(EDGE_RIGHT, width=54)}
</div>
<div class="card">
  <b>{T["s3_left"]}</b> · {alg_html(EDGE_LEFT)}
  {flow(cap(l0, T["s3_l0"]), arrow(T["s3_left_alg"], EDGE_LEFT), cap(l1, T["s3_done"]))}
  {moves_row(EDGE_LEFT, width=54)}
</div>
<div class="warn">{T["s3_stuck"]}</div>
''')

    # ------------------------------------------------------------------ 4 yellow cross
    yk = lambda s, c: s[1] == (0, 1, 0) and (s[0][0] == 0 or s[0][2] == 0) and c == 'U'
    yc = [top(st[k], yk, width=112, fid=f'ycross_{k}') for k in ('dot', 'L9', 'line', 'cross')]
    page(f'''
<h2><span class="num">4</span>{T["s4_title"]}</h2>
<p class="goal">{T["s4_goal"]}</p>
<p>{T["s4_alg"]} {alg_html(YELLOW_CROSS)}</p>
{moves_row(YELLOW_CROSS, width=58)}
<h3>{T["s4_hold_h"]}</h3>
{flow(cap(yc[0], T["s4_dot"]), arrow(T["alg"], YELLOW_CROSS), cap(yc[1], T["s4_L"]), arrow(T["alg"], YELLOW_CROSS), cap(yc[2], T["s4_line"]), arrow(T["alg"], YELLOW_CROSS), cap(yc[3], T["s4_cross"]))}
<div class="grid2">
  <div class="card"><div class="row">{top(st['L_out'], yk, width=92, fid='ycross_L_out')}<div class="small" style="flex:1">{T["s4_Lout"].format(turn=pretty(ex.moves['L_turn']))}</div></div></div>
  <div class="card"><div class="row">{top(st['vline'], yk, width=92, fid='ycross_vline')}<div class="small" style="flex:1">{T["s4_vline"]}</div></div></div>
</div>
<div class="tip">{T["s4_tip"]}</div>
''')

    # ------------------------------------------------------------------ 5 yellow edges
    ek = lambda s, c: _is_center(s) or (_is_edge(s[0]) and s[0][1] == 1)
    cell_of = {'back': (0, -1), 'right': (1, 0), 'front': (0, 1), 'left': (-1, 0)}
    al = lambda s: [cell_of[n] for n in sorted(C.aligned_edges(s))]
    e0 = top(st['edges_before'], ek, width=112, highlight=al(st['edges_before']), swaps=[((0, 1), (-1, 0))], bow=0.0, fid='yedges0')
    e1 = top(SOLVED, ek, width=112, highlight=al(SOLVED), fid='yedges1')
    o = [top(st[k], ek, width=92, highlight=al(st[k]), fid=f'yedges_{k}') for k in ('opp0', 'opp1', 'opp2', 'opp3')]
    page(f'''
<h2><span class="num">5</span>{T["s5_title"]}</h2>
<p class="goal">{T["s5_goal"]}</p>
<p>{T["s5_steps"]}</p>
<p>{alg_html(YELLOW_EDGES)}</p>
{moves_row(YELLOW_EDGES, width=56)}
{flow(cap(e0, T["s5_e0"]), arrow(T["alg"], YELLOW_EDGES), cap(e1, T["s5_e1"]))}
<div class="warn">{T["s5_warn"]}</div>
<h3>{T["s5_opp_h"]}</h3>
<p>{T["s5_opp"]}</p>
{flow(cap(o[0], T["s5_o0"]), arrow(T["s5_alg_then"].format(u=pretty(ex.moves['opp_u'])), YELLOW_EDGES + ' ' + ex.moves['opp_u']), cap(o[1], T["s5_o1"]), arrow(T["rotate"][ex.moves['opp_y']], ex.moves['opp_y']), cap(o[2], T["s5_o2"]), arrow(T["alg"], YELLOW_EDGES), cap(o[3], T["s5_o3"]))}
<p class="small">{T["s5_grey"]}</p>
''')

    # ------------------------------------------------------------------ 6 yellow corners position
    c0 = top(st['corners_before'], width=165, highlight=[(-1, 1)], arrows=ex.data['corner_cycle'], bow=0.1, fid='ycorners0')
    c1 = top(SOLVED, width=165, highlight=[(-1, 1), (1, 1), (1, -1), (-1, -1)], fid='ycorners1')
    page(f'''
<h2><span class="num">6</span>{T["s6_title"]}</h2>
<p class="goal">{T["s6_goal"]}</p>
<p>{T["s6_def"]}</p>
<p>{T["s6_steps"]}</p>
<p>{alg_html(YELLOW_CORNERS)}</p>
{moves_row(YELLOW_CORNERS, width=56)}
{flow(cap(c0, T["s6_c0"]), arrow(T["alg"], YELLOW_CORNERS), cap(c1, T["s6_c1"]))}
<div class="grid2">
  <div class="card">{T["s6_zero"]}</div>
  <div class="card">{T["s6_never2"]}</div>
</div>
''')

    # ------------------------------------------------------------------ 7 orientation
    frames = ex.data['orient_frames']
    items = []
    for i, (state, moves) in enumerate(frames):
        if i:
            items.append(arrow(move_label(moves), moves))
        last = i == len(frames) - 1
        items.append(iso(state, view=(1, -1, 1), width=94, highlight=[] if last else piece_hl((1, -1, 1)), fid=f'orient{i}'))
    page(f'''
<h2><span class="num">7</span>{T["s7_title"]}</h2>
<p class="goal">{T["s7_goal"]}</p>
<p>{T["s7_steps"]}</p>
{moves_row(SEXY + " D'", width=56)}
{flow(*items, tight=True)}
<p class="small" style="text-align:center">{T["s7_cap"]}</p>
<div class="warn"><b class="t">{T["s7_warn_h"]}</b><ol style="margin:1mm 0 0;padding-left:5mm">{''.join(f'<li>{x}</li>' for x in T["s7_warn"])}</ol></div>
''')

    # ------------------------------------------------------------------ troubleshooting
    tf = top(st['imp_flip'], yk, width=96, fid='imp_flip')
    ts = top(st['imp_swap'], width=96, highlight=[(1, -1), (-1, -1)], fid='imp_swap')
    tt = iso(st['imp_twist'], view=(1, -1, 1), width=96, fid='imp_twist')
    rows = ''.join(f'<tr><td>{fig}</td><td><b>{a}</b><br>{b}</td></tr>' for fig, (a, b) in zip((tf, ts, tt), T["tr_rows"]))
    page(f'''
<h2><span class="num">!</span>{T["tr_title"]}</h2>
<p class="goal">{T["tr_goal"]}</p>
<p>{T["tr_intro"]}</p>
<table class="trouble">{rows}</table>
<div class="tip">{T["tr_fix"]}</div>
<div class="warn">{T["tr_other"]}</div>
<h3>{T["gold_h"]}</h3>
<ul>{''.join(f'<li>{x}</li>' for x in T["gold"])}</ul>
''')

    # ------------------------------------------------------------------ summary + verification
    algs = [SEXY, EDGE_RIGHT, EDGE_LEFT, YELLOW_CROSS, YELLOW_EDGES, YELLOW_CORNERS, SEXY]
    tr = ''.join(f'<tr><td>{n}</td><td><b>{what}</b></td><td>{alg_html(a)}</td><td>{how}</td></tr>'
                 for (n, what, how), a in zip(T["sum_rows"], algs))
    checks = ''.join(f'<li>{T["checks"][k].format(**p)}</li>' for k, p in ex.checks)
    page(f'''
<h2>{T["sum_title"]}</h2>
<table><tr>{''.join(f'<th>{h}</th>' for h in T["sum_head"])}</tr>{tr}</table>
<h3>{T["ver_h"]}</h3>
<p class="small">{T["ver_intro"].format(n=len(ex.checks))}</p>
<ul class="small" style="columns:2;column-gap:8mm;font-size:8.2pt">{checks}</ul>
''')

    return (f'<!DOCTYPE html><html lang="{T["lang"]}"><head><meta charset="utf-8"><title>{T["title"]} - {author}</title>'
            f'<style>{CSS}</style></head><body>{"".join(pages)}</body></html>')
