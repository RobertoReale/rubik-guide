"""English texts."""

T = {
    'lang': 'en',
    'front': 'FRONT',
    'footer': "The Rubik's Cube · Layer by layer method",
    'alg': 'algorithm',
    'grey_note': 'Grey pieces do not matter at this point.',

    # cover
    'cover_tag': "BEGINNER'S GUIDE",
    'title': "The 3×3 Rubik's Cube",
    'subtitle': 'The layer by layer method, step by step',
    'by': 'by',
    'steps_title': 'The 7 steps',
    'steps': ['White cross', 'White corners (1st layer)', '2nd layer edges', 'Yellow cross',
              'Yellow edges in place', 'Yellow corners in place', 'Yellow corners oriented'],
    'cover_note': 'Every algorithm and every drawing in this guide was generated and checked with a cube simulator '
                  '(see the last page). At the end you will also find what to do if the cube cannot be solved.',

    # 0 notation
    'n_title': 'How to read this guide',
    'n_pieces_h': 'The pieces',
    'n_pieces_1': 'The cube has <b>6 centres</b>, <b>12 edges</b> (2 colours) and <b>8 corners</b> (3 colours). Centres never move: '
                  'the colour of the centre <b>is the colour of the face</b>.',
    'n_pieces_2': 'Colours in this guide: white opposite yellow, green opposite blue, red opposite orange. '
                  'If your cube has different colours, the method does not change.',
    'n_hold_h': 'How to hold the cube',
    'n_hold': 'From step 1 to step 6: <b>white down, yellow up</b>. In step 7 the cube is turned upside down: <b>yellow down</b>. '
              'Layers are counted from the bottom: 1st (white), 2nd (middle), 3rd (yellow).',
    'anatomy': {'corner': 'corner', 'edge': 'edge', 'center': 'centre'},
    'n_anatomy_cap': 'One face seen from the front',
    'n_iso_cap': 'Yellow up, green in front,<br>orange on the right',
    'n_moves_h': 'The moves',
    'n_moves_1': 'Each letter is a face: <b>R</b> right, <b>L</b> left, <b>U</b> up, <b>D</b> down, <b>F</b> front '
                 '(the back face, B, is not needed). The letter alone is a quarter turn <b>clockwise as seen when looking straight at that '
                 'face</b>; with a prime (<b>R′</b>) the turn is counter-clockwise; with a <b>2</b> (<b>U2</b>) it is a half turn, in either direction.',
    'n_moves_2': 'The boxes always show the cube <b>from the front</b>: the arrow shows where the front stickers go.',
    'n_LD_tip': '<b>Watch out for L and D.</b> L is "clockwise looking at the left face", so seen from the front the left column goes '
                '<b>down</b>. D is "clockwise looking from below", so seen from the front the bottom row goes <b>to the right</b>.',
    'n_afterR_cap': 'Solved cube after <b>R</b>:<br>the right column went up',
    'n_conv_h': 'Two conventions',
    'n_sexy': 'Used in steps 2 and 7. Done 6 times in a row it brings the cube back to where it was.',
    'n_topview': '<b>Top view</b>: in the drawings of the yellow face the bottom side is always the <b>FRONT</b> (it is written below), '
                 'the top side is the back. The strips around it are the colours on the sides.',
    'n_layer_vs_cube': '<b class="t">Turning a layer ≠ turning the whole cube.</b> "Turn U" moves only the top layer. '
                       '"Turn the whole cube" means changing the face you hold in front without moving any layer: '
                       'the centres move together with everything else.',

    # 1 white cross
    's1_title': 'White cross',
    's1_goal': 'Goal: 4 white edges around the white centre, each with its other colour matching the centre of the side face.',
    's1_a_h': 'a) The daisy',
    's1_a': 'Hold the cube <b>yellow up</b>. Bring the 4 white edges around the yellow centre, with the <b>white facing up</b>: '
            'they look like the petals of a flower. No algorithm is needed: move one edge at a time, turning the U layer first so '
            'that you do not break the petals already in place.',
    's1_daisy_cap': 'The daisy seen from above',
    's1_b_h': 'b) From daisy to cross',
    's1_b': 'Hold in front a face that does not have its white edge at the bottom yet. Turn <b>U</b> until the petal '
            '<b>in front</b> has its side colour equal to the front centre. Then do <b>F2</b>: the edge goes to the bottom, white '
            'side down. Turn the whole cube and repeat with the other faces.',
    's1_d0': 'Front petal: side<br>colour ≠ centre',
    's1_d1': 'Now the front petal<br>matches the centre',
    's1_d2': 'The edge is in place<br>at the bottom',
    's1_c_h': 'c) Result',
    's1_cross_cap': 'The bottom seen from below<br>(front-right side)',
    's1_c': 'White cross <b>at the bottom</b>, and every white edge has its other colour <b>matching the centre</b> of its side face. '
            'If even one colour does not match, the cross is wrong: do it again.',
    's1_tip': 'If you prefer to build the cross intuitively with white on top, that is fine: at the end turn the cube over so that white is at the bottom.',

    # 2 white corners
    's2_title': 'White corners (1st layer)',
    's2_goal': 'Goal: complete the white face, with every corner matching the centres on the sides.',
    's2_steps': '<b>1.</b> Find a corner with white in the top layer. <b>2.</b> Turn <b>U</b> until the corner is '
                '<b>exactly above its place</b>, i.e. between the centres of its other two colours. <b>3.</b> Turn the whole cube so '
                'that it is <b>top front right</b>. <b>4.</b> Repeat the Sexy Move until the corner has gone down into its place.',
    's2_count_h': 'How many Sexy Moves',
    'white_dir': {'R': 'white on the <b>right</b>', 'U': 'white on <b>top</b>', 'F': 'white in <b>front</b>'},
    's2_done_cap': 'After: the corner is in place',
    's2_note': 'Purple outlines show the corner to solve. Grey pieces do not matter at this point. '
               'The number of Sexy Moves depends only on where the white faces; you can also just repeat it until the corner is in place.',
    's2_stuck': '<b class="t">Stuck corner.</b> If a white corner is already at the bottom but in the wrong place or twisted, '
                '<b>turn the whole cube</b> (not the D layer, which would break the cross) until it is bottom front right. Do <b>one</b> '
                'Sexy Move: the corner comes up and you insert it as above.',
    's2_s0': 'Twisted corner<br>bottom right',
    's2_s1': 'Now it is on top: insert it<br>as in the cases above',

    # 3 second layer
    's3_title': '2nd layer edges',
    's3_goal': 'Goal: complete the first two layers. White always at the bottom.',
    's3_steps': '<b>1.</b> Find an edge <b>without yellow</b> in the top layer. <b>2.</b> Turn <b>U</b> until the colour on the '
                '<b>side</b> of the edge matches the centre below it, and hold that face in front. <b>3.</b> Look at the colour '
                '<b>on top</b> of the edge: if it matches the right centre use the <b>right</b> algorithm, if it matches the left '
                'centre use the <b>left</b> one.',
    's3_right': 'To the right', 's3_left': 'To the left',
    's3_right_alg': 'right algorithm', 's3_left_alg': 'left algorithm',
    's3_r0': 'Side = front centre,<br>top = right centre',
    's3_l0': 'Side = front centre,<br>top = left centre',
    's3_done': 'Edge in place',
    's3_stuck': '<b class="t">Stuck edge.</b> If only edges with yellow are left on top but a 2nd layer edge is in the wrong place or '
                'flipped, put that slot front right (or left) and do the right (or left) algorithm with any yellow edge: '
                'the stuck edge comes up and you can then insert it normally.',

    # 4 yellow cross
    's4_title': 'Yellow cross',
    's4_goal': 'Goal: 4 edges with yellow facing up. Corners do not matter yet (grey in the drawings).',
    's4_alg': 'Always the same algorithm:',
    's4_hold_h': 'How to hold the cube before the algorithm',
    's4_dot': '<b>Dot</b><br>from any side',
    's4_L': '<b>L</b> back + left<br>(clock hands at 9:00)',
    's4_line': '<b>Horizontal line</b><br>from left to right',
    's4_cross': '<b>Cross</b>',
    's4_Lout': 'From the dot, the L appears <b>in another position</b> (here front + right). Before doing the algorithm again, '
               'turn U ({turn}) until it is back and left, like clock hands at 9:00.',
    's4_vline': 'The line must be <b>horizontal</b>. If it is vertical, as here, turn U a quarter turn: with a vertical line '
                'the algorithm would take you back to the dot.',
    's4_tip': 'During this step the top row of the side faces may look scrambled: that is normal. The first two layers are not touched.',

    # 5 yellow edges
    's5_title': 'Yellow edges in place',
    's5_goal': 'Goal: every yellow edge has its side colour matching the centre of its face.',
    's5_steps': '<b>1.</b> Turn <b>U</b> until at least 2 edges are aligned with their centres (this is always possible). <b>2.</b> If '
                'they are <b>next to each other</b>, turn <b>the whole cube</b> until they are <b>back and right</b>. <b>3.</b> Do the '
                'algorithm: it swaps the front edge with the left one and leaves the other two in place.',
    's5_e0': 'Back and right correct (purple);<br>front and left swapped',
    's5_e1': 'All 4 aligned',
    's5_warn': '<b class="t">Do not use U to move them back and right.</b> Turning U would take the two edges away from their '
               'centres. To put them back and right, turn the whole cube.',
    's5_opp_h': 'Opposite edges',
    's5_opp': 'If the only two aligned edges are <b>opposite</b> (front and back, or left and right), do the algorithm once from '
              'any side. Then start again from point 1: you will find two edges next to each other.',
    's5_alg_then': 'algorithm,<br>then {u}',
    'rotate': {'y': 'turn the whole cube ¼ turn (like U)', "y'": 'turn the whole cube ¼ turn (like U′)', 'y2': 'turn the whole cube ½ turn', '': ''},
    's5_o0': 'Only front and back<br>aligned', 's5_o1': 'Now two<br>neighbours aligned', 's5_o2': 'Back and right', 's5_o3': 'Done',
    's5_grey': 'Grey corners do not matter yet: the algorithm moves them, and that is normal.',

    # 6 corner positions
    's6_title': 'Yellow corners in place',
    's6_goal': 'Goal: every corner in its place, even if twisted (orientation is fixed in step 7).',
    's6_def': 'A corner is <b>in its place</b> when its 3 colours are the same as the 3 centres around it, in any order.',
    's6_steps': '<b>1.</b> Find a corner in its place and <b>turn the whole cube</b> until it is <b>front left</b>. <b>2.</b> Do the '
                'algorithm: the front-left corner stays where it is and the other 3 rotate among themselves, as the arrows show. '
                '<b>3.</b> If they are not all in place yet, do it a second time.',
    's6_c0': 'Front left (purple) is in its place;<br>the arrows show where the other 3 go',
    's6_c1': 'All 4 in their place',
    's6_zero': '<b>No corner in its place?</b><br>Do the algorithm once from any side: afterwards at least one corner will be in its '
               'place. Then start again from point 1.',
    's6_never2': '<b>Never exactly 2.</b><br>With the edges already in place you never get exactly 2 corners in their place: '
                 'there is 1, or none, or all 4. If you see 2, read the page "If the cube cannot be solved".',

    # 7 orientation
    's7_title': 'Yellow corners oriented (last step)',
    's7_goal': 'Goal: yellow facing down on every corner, and the cube is solved.',
    's7_steps': '<b>1.</b> <b>Turn the cube upside down</b>: yellow down, white up. Keep the same face in front and <b>do not turn the '
                'whole cube again</b> until the end. <b>2.</b> Move only the bottom layer (<b>D′</b>) until the bottom front right '
                'corner has its yellow <b>not</b> facing down. <b>3.</b> Repeat the Sexy Move until the yellow of that corner faces '
                'down. <b>4.</b> Go back to point 2 with the next corner. <b>5.</b> At the end turn D until the sides are aligned.',
    's7_cap': 'A real example, computed by the simulator: cube seen from the front right and <b>from below</b> (yellow at the bottom). '
              'Purple outline = bottom front right corner.',
    's7_warn_h': 'Important',
    's7_warn': ['<b>Always</b> finish the Sexy Move with the final U′, even if the yellow already went down after the R′. Each corner '
                'needs 2 or 4 complete Sexy Moves.',
                'Halfway through, the upper layers look ruined: <b>that is normal</b>. Do not turn the whole cube and do not fix '
                'anything: everything comes back with the last corner.',
                'Between corners move <b>only the D layer</b>. At the end align it with D, D′ or D2.'],

    # troubleshooting
    'tr_title': 'If the cube cannot be solved',
    'tr_goal': 'Three situations that are impossible on a normal cube: if you see one, the problem is the cube, not the method.',
    'tr_intro': 'If a piece was twisted by hand, popped out and was put back wrongly, or the cube was taken apart and reassembled at '
                'random, the cube can become <b>unsolvable</b>. This is how to recognise it (the cases were verified with the simulator):',
    'tr_rows': [('In step 4 you see 1 or 3 yellow edges on top',
                 'The yellow cross never comes, whatever you do: on a normal cube the yellow edges on top are always 0, 2 or 4. '
                 'Cause: <b>one flipped edge</b>.'),
                ('In step 6 you have 2 corners in place, or always 0',
                 'You never get exactly one corner in place, even repeating the algorithm from different sides. '
                 'Cause: <b>two swapped pieces</b>.'),
                ('In step 7 all yellow is down, but the top is scrambled',
                 'The upper layers do not come back and no D turn fixes them. Cause: <b>one twisted corner</b>.')],
    'tr_fix': '<b>How to fix it.</b> Twisted corner: twist it by hand in the right direction (many cubes allow this). '
              'Flipped edge: turn a layer by 45°, gently lever the edge out and put it back flipped. '
              'Swapped pieces: take the two pieces out and swap them. In every case the safest fix is to take the cube apart and '
              'reassemble it solved.',
    'tr_other': '<b class="t">Before taking it apart,</b> check that you held the cube as each step asks (white down until step 6, '
                'yellow down in step 7) and that you told "turn U" apart from "turn the whole cube": that is almost always the mistake.',

    # summary
    'sum_title': 'Algorithm summary',
    'sum_head': ['Step', 'What', 'Algorithm', 'How to hold the cube'],
    'sum_rows': [('2', 'White corners', 'Corner top front right, above its place; white on the right 1, on top 3, in front 5 times'),
                 ('3', 'Edge to the right', 'Edge top front, side = front centre, top = right centre'),
                 ('3', 'Edge to the left', 'Edge top front, side = front centre, top = left centre'),
                 ('4', 'Yellow cross', 'L back + left; horizontal line; dot from any side'),
                 ('5', 'Yellow edges', 'Two correct edges back and right (turn the whole cube)'),
                 ('6', 'Yellow corners: place', 'Correct corner front left (turn the whole cube)'),
                 ('7', 'Yellow corners: orientation', 'Yellow down; corner bottom front right; then only D′')],
    'gold_h': 'Golden rules',
    'gold': ['Centres never move: they tell you where every piece goes.',
             '"Turn U" and "turn the whole cube" are different things: read carefully which one each step asks for.',
             'If an algorithm does not work, the cube was almost always held the wrong way: check the column "How to hold the cube".'],
    'ver_h': 'How this guide was verified',
    'ver_intro': 'A cube simulator executed every move and every algorithm. The arrows and all the cube drawings are generated from '
                 'the simulated state, not drawn by hand. A second check, using an external library (pycuber), verifies every '
                 'drawing in this document. Checks passed ({n}):',
    'checks': {
        'arrows': 'Move arrows computed by the simulator (R up, L down, U left, D right, F clockwise)',
        'sexy6': 'The Sexy Move repeated 6 times (and not fewer) brings the cube back',
        'daisy_petals': 'Daisy: the 4 white edges are on top with white facing up',
        'daisy_random': 'Daisy → cross: {n} random daisies become a correct white cross',
        'corner_counts': 'White corners: white right 1, top 3, front 5 Sexy Moves',
        'corner_counts_random': 'White corners: confirmed on {n} random states',
        'corner_stuck': 'Stuck corner: one Sexy Move brings it to the top front right ({n} cases)',
        'corner_stuck_example': 'Valid stuck-corner example',
        'edge_right_start': 'Edge to the right: starting position as described',
        'edge_left_start': 'Edge to the left: starting position as described',
        'edges_random': '2nd layer: the procedure works on {n} random states, stuck edges included',
        'cross_dot': 'Yellow cross: from the dot an L appears front + right',
        'cross_L': 'Yellow cross: L back + left → horizontal line',
        'cross_line': 'Yellow cross: horizontal line → cross',
        'cross_vline': 'Yellow cross: vertical line → back to the dot',
        'cross_random': 'Yellow cross: confirmed on {n} random states, first two layers untouched',
        'yedges_example': 'Yellow edges: example with back and right correct',
        'yedges_solves': 'Yellow edges: the algorithm solves them all',
        'yedges_opposite_example': 'Yellow edges: opposite-case example solved as described',
        'yedges_always2': 'Yellow edges: turning U always aligns at least 2 ({n} cases)',
        'yedges_fixed': 'Yellow edges: back and right stay, front and left are swapped ({n} cases)',
        'yedges_random': 'Yellow edges: the full procedure works on {n} random states',
        'ycorners_example': 'Yellow corners: example with only front-left in place',
        'ycorners_solves': 'Yellow corners: the algorithm puts them all in place',
        'ycorners_cycle': 'Yellow corners: front-left stays, the other 3 move as the arrows show',
        'ycorners_never2': 'Yellow corners: never exactly 2 in place ({n} cases)',
        'ycorners_random': 'Yellow corners: the full procedure works on {n} random states',
        'flip_z2': 'Upside down: yellow down, same face in front',
        'orient_example': 'Orientation: the drawn example ends with the solved cube',
        'orient_random': 'Orientation: {n} random cases solved, always 2 or 4 Sexy Moves per corner',
        'imp_flip': 'Impossible cube: with one flipped edge the yellow edges on top are always 1 or 3',
        'imp_flip_example': 'Flipped-edge example (3 yellow edges on top)',
        'imp_swap_example': 'Two swapped corners example (2 in place)',
        'imp_swap': 'Impossible cube: with two swapped pieces the corners in place are always 0 or 2 ({n} cases)',
        'imp_twist': 'Impossible cube: with one twisted corner step 7 does not restore the upper layers',
    },
}
