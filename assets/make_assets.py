#!/usr/bin/env python3
"""Generates the six animated SVG graphics of the README (standard library only), in a night highway style.
Run:  python3 make_assets.py
Writes: banner.svg, attack-timeline.svg, pohlig-hellman.svg, shamir-sum.svg, tide-stack.svg, heap-cage.svg"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
MONO = "Consolas,'SFMono-Regular','Courier New',monospace"
SANS = "'Segoe UI','Helvetica Neue',Arial,sans-serif"
INK, PNK, AMB, CYA, LIM, RED, CARD, DIM, STEEL = '#fbf4ff', '#ff3d9a', '#ffb020', '#3df0ff', '#b6ff3d', '#ff5a5a', '#171225', '#6c5f8c', '#b9aedc'

STYLE = '''<style>
@keyframes pulse{0%,100%{opacity:.3}50%{opacity:1}}
@keyframes flow{to{stroke-dashoffset:-56}}
@keyframes road{to{stroke-dashoffset:-64}}
@keyframes blink{0%,100%{opacity:1}50%{opacity:.2}}
.pulse{animation:pulse 1.7s ease-in-out infinite}
.flow{stroke-dasharray:10 8;animation:flow 1.4s linear infinite}
.road{stroke-dasharray:32 32;animation:road 1.6s linear infinite}
.blink{animation:blink 1.2s steps(2) infinite}
</style>'''

def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
def text(x, y, s, size=14, fill=INK, weight='normal', anchor='start', family=MONO, spacing=0):
    sp = ' letter-spacing="%s"' % spacing if spacing else ''
    return '<text x="%.1f" y="%.1f" font-family="%s" font-size="%s" font-weight="%s" fill="%s" text-anchor="%s"%s>%s</text>' % (x, y, family, size, weight, fill, anchor, sp, esc(s))
def box(x, y, w, h, stroke=DIM, fill=CARD, r=10, sw=2, extra=''):
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%d" fill="%s" stroke="%s" stroke-width="%s"%s/>' % (x, y, w, h, r, fill, stroke, sw, extra)
def pill(x, y, w, h, label, fill, tc='#0d0b14', size=12):
    return '<rect x="%d" y="%d" width="%d" height="%d" rx="%d" fill="%s"/>' % (x, y, w, h, h // 2, fill) + text(x + w / 2, y + h / 2 + size * 0.35, label, size, tc, 'bold', 'middle')
def defs():
    return ('<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0d0b14"/><stop offset="1" stop-color="#1c1030"/></linearGradient>'
            '<pattern id="stars" width="44" height="44" patternUnits="userSpaceOnUse"><circle cx="6" cy="9" r="1.2" fill="#8a7ab8" opacity=".5"/><circle cx="30" cy="30" r="0.9" fill="#8a7ab8" opacity=".4"/></pattern>'
            '<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#ffb020"/></marker>'
            '<filter id="blur"><feGaussianBlur stdDeviation="6"/></filter></defs>')
def svg(w, h, body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" role="img">\n%s\n%s\n'
            '<rect width="%d" height="%d" rx="18" fill="url(#bg)"/><rect width="%d" height="%d" rx="18" fill="url(#stars)"/>\n%s\n</svg>\n') % (w, h, w, h, STYLE, defs(), w, h, w, h, body)
def arrow(x1, y1, x2, y2, col=AMB):
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="3" class="flow" marker-end="url(#arr)"/>' % (x1, y1, x2, y2, col)
def title(t, sub):
    return [text(40, 52, t, 24, INK, '800', 'start', SANS, 3), text(40, 80, sub, 14.5, DIM, 'normal', 'start', SANS)]

def banner():
    W, H = 1200, 460
    b = []
    # the road: a slightly curved highway from the left to the right, with a dashed center line that moves
    b.append('<path d="M-20,380 C300,330 520,420 820,360 S1100,330 1230,350" fill="none" stroke="#241a3a" stroke-width="64" stroke-linecap="round"/>')
    b.append('<path d="M-20,380 C300,330 520,420 820,360 S1100,330 1230,350" fill="none" stroke="%s" stroke-width="4" class="road" opacity=".9"/>' % AMB)
    # five milestones above the road
    miles = [(420, 'SCADA BREACH', '300', 'Forensics', CYA), (590, 'CARBON CIPHER', '300', 'Crypto', PNK), (760, 'ZECHEN TRESOR', '200', 'Crypto', AMB),
             (930, 'TIDE MONITOR', '350', 'Pwn', LIM), (1100, 'HEAP SCHLEUSE', '400', 'Pwn', RED)]
    ys = [352, 372, 392, 362, 348]
    for (x, n, p, c, col), y in zip(miles, ys):
        b.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3"/>' % (x, y - 22, x, y - 70, STEEL))
        b.append(box(x - 78, y - 128, 156, 58, col, CARD, 8, 2.5))
        b.append(text(x, y - 104, n, 12.5, col, 'bold', 'middle')); b.append(text(x, y - 82, '%s pts  %s' % (p, c), 11.5, STEEL, 'bold', 'middle'))
        b.append('<circle cx="%d" cy="%d" r="5" fill="%s" class="pulse"/>' % (x, y - 70, col))
    b.append(text(58, 96, 'TIRANA', 66, PNK, '800', 'start', SANS, 4))
    b.append(text(58, 152, 'TO BOCHUM', 66, CYA, '800', 'start', SANS, 4))
    b.append(text(60, 196, 'Forensics, crypto and pwn: five stops on the road to the Ruhr area.', 18, '#d9cff2', 'normal', 'start', SANS))
    x = 60
    for lab, col, w in (('FORENSICS', CYA, 104), ('CRYPTO', PNK, 80), ('PWN', LIM, 60)):
        b.append(pill(x, 222, w, 30, lab, col)); x += w + 10
    b.append(text(1140, 80, '1550', 54, AMB, '800', 'end', SANS, 2)); b.append(text(1140, 106, 'points', 18, STEEL, 'bold', 'end', SANS, 2))
    b.append(text(1140, 440, 'exploitcartel', 14, '#5a4d7a', 'bold', 'end'))
    return svg(W, H, '\n'.join(b))

def attack_timeline():
    W, H = 1100, 500
    b = title('ONE NIGHT, ONE SESSION, 17 MINUTES OF DAMAGE', 'times from the sample VPN log and terminal history, all on 2025-03-18 unless noted')
    # axis
    b.append('<line x1="60" y1="210" x2="1040" y2="210" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % DIM)
    ev = [(60, '03-01 06:02:11', 'first legit auth', 'mhoffmann', LIM, 'up'), (300, '03:14:22', 'fingerprint mismatch', 'from 185.220.101.45', RED, 'down'),
          (390, '03:16:40', 'whoami', 'first command', AMB, 'up'), (470, '03:21:48', 'set pump.zz07.', 'emergency_shutoff disabled', RED, 'down'),
          (600, '03:24:30', 'tar czf /tmp/.c.tgz', 'conf + logs packed', AMB, 'up'), (730, '03:26:11', 'curl -F file=@...', 'exfil to :8443', RED, 'down'),
          (860, '03:27:03', 'rm /tmp/.c.tgz', 'evidence removed', AMB, 'up'), (1000, '05:41:09', 'SIGUSR1 reset', 'session ends', STEEL, 'down')]
    for x, t, l1, l2, col, side in ev:
        b.append('<circle cx="%d" cy="210" r="8" fill="%s"/><circle cx="%d" cy="210" r="16" fill="%s" opacity=".35" filter="url(#blur)" class="pulse"/>' % (x, col, x, col))
        if side == 'up':
            b.append('<line x1="%d" y1="202" x2="%d" y2="150" stroke="%s" stroke-width="2"/>' % (x, x, col))
            b.append(text(x, 138, t, 12.5, col, 'bold', 'middle')); b.append(text(x, 120, l1, 11.5, INK, 'bold', 'middle')); b.append(text(x, 104, l2, 10.5, STEEL, 'normal', 'middle'))
        else:
            b.append('<line x1="%d" y1="218" x2="%d" y2="270" stroke="%s" stroke-width="2"/>' % (x, x, col))
            b.append(text(x, 288, t, 12.5, col, 'bold', 'middle')); b.append(text(x, 306, l1, 11.5, INK, 'bold', 'middle')); b.append(text(x, 322, l2, 10.5, STEEL, 'normal', 'middle'))
    b.append('<rect x="300" y="200" width="700" height="20" rx="10" fill="%s" opacity=".18"/>' % RED)
    b.append(text(650, 244, 'attacker session', 12, RED, 'bold', 'middle'))
    b.append(box(40, 356, 480, 112, CYA, CARD, 12, 2.5)); b.append(text(60, 386, 'what the VPN log proves', 14, CYA, 'bold'))
    b.append(text(60, 412, 'gateway 10.200.5.1:1194/udp', 12.5, INK)); b.append(text(60, 434, 'attacker 185.220.101.45 = later C2 address', 12.5, INK)); b.append(text(60, 456, 'spoofed cert Kp9Xm3NqTr7Ys4Fw2Jv8McBdRgHn1Uo6Lb5Xi2Qe7Nt', 11.5, AMB, 'bold'))
    b.append(box(540, 356, 520, 112, PNK, CARD, 12, 2.5)); b.append(text(560, 386, 'what the terminal history proves', 14, PNK, 'bold'))
    b.append(text(560, 412, 'whoami, then a safety control switched off', 12.5, INK)); b.append(text(560, 434, 'http://185.220.101.45:8443/exfil/upload', 12.5, AMB, 'bold')); b.append(text(560, 456, 'same IP as the login: the C2 and the VPN source match', 12.5, INK))
    return svg(W, H, '\n'.join(b))

def pohlig_hellman():
    W, H = 1100, 520
    b = title('A SMOOTH ORDER FALLS APART PRIME BY PRIME', 'Pohlig-Hellman: solve d in each small subgroup, then glue the pieces with the CRT')
    blocks = [(2, 8, 256), (3, 5, 243), (5, 3, 125), (7, 2, 49), (11, 1, 11), (13, 1, 13), (17, 1, 17), (19, 1, 19), (23, 1, 23), (29, 1, 29)]
    cols = [CYA, PNK, AMB, LIM, CYA, PNK, AMB, LIM, CYA, PNK]
    b.append(text(40, 124, 'n = 2^8 x 3^5 x 5^3 x 7^2 x 11 x 13 x 17 x 19 x 23 x 29 = 11,738,611,396,512,000', 13.5, INK, 'bold'))
    x = 40
    for (q, e, m), col in zip(blocks, cols):
        w = max(34, m ** 0.5 * 3.1)
        b.append(box(x, 146, w, 52, col, CARD, 6, 2.5)); b.append(text(x + w / 2, 168, '%d^%d' % (q, e) if e > 1 else str(q), 12.5, col, 'bold', 'middle')); b.append(text(x + w / 2, 188, str(m), 11, STEEL, 'normal', 'middle'))
        b.append('<line x1="%.1f" y1="198" x2="%.1f" y2="262" stroke="%s" stroke-width="2" class="flow"/>' % (x + w / 2, x + w / 2, col))
        x += w + 6
    b.append(box(40, 262, 1020, 64, AMB, CARD, 12, 2.5))
    b.append(text(56, 290, 'in every subgroup the table is tiny: at most 29 points to try (baby-step giant-step on a prime power)', 13.5, INK, 'bold'))
    b.append(text(56, 312, 'plain BSGS on the whole group would need about 108 million steps; here the work is the sum of the small parts', 12.5, STEEL))
    b.append(arrow(550, 330, 550, 362, AMB))
    b.append(box(40, 366, 480, 128, LIM, CARD, 12, 2.5)); b.append(text(60, 396, 'CRT puts d together', 14.5, LIM, 'bold'))
    b.append(text(60, 422, 'd = 6411794052007890', 14.5, INK, 'bold')); b.append(text(60, 446, 'check: d*G == Q', 13, '#d9cff2')); b.append(text(60, 470, 'key = SHA256(str(d)), XOR with the cipher text', 12.5, '#d9cff2'))
    b.append(box(540, 366, 520, 128, CYA, CARD, 12, 2.5)); b.append(text(560, 396, 'the sample curve of the images', 14.5, CYA, 'bold'))
    b.append(text(560, 420, 'p = 16777259   n = 2^2 x 3^5 x 5 x 7 x 17 x 29', 12.5, INK)); b.append(text(560, 442, 'residues: 1 mod 4, 242 mod 243, 2 mod 5,', 12.5, '#d9cff2')); b.append(text(560, 462, '2 mod 7, 11 mod 17, 11 mod 29  ->  d = 14751557', 12.5, AMB, 'bold'))
    b.append(text(560, 482, 'different numbers, same method', 12, STEEL))
    return svg(W, H, '\n'.join(b))

def shamir_sum():
    W, H = 1100, 500
    b = title('THE COEFFICIENTS ALWAYS ADD UP TO ONE', 'integer Lagrange coefficients at 0, so the shares of all parties add up to the secret d')
    rows = [(1, [2, -1]), (2, [3, -3, 1]), (3, [4, -6, 4, -1]), (4, [5, -10, 10, -5, 1]), (5, [6, -15, 20, -15, 6, -1])]
    for i, (n, cs) in enumerate(rows):
        y = 112 + i * 50
        b.append(box(40, y, 560, 40, CYA if i % 2 == 0 else PNK, CARD, 8, 2))
        b.append(text(56, y + 25, 'n_ops=%d' % n, 13, STEEL, 'bold'))
        b.append(text(150, y + 25, '[' + ', '.join(str(c) for c in cs) + ']', 14, INK, 'bold'))
        b.append(box(500, y + 6, 88, 28, LIM, '#1a2a0a', 6, 2)); b.append(text(544, y + 25, 'sum = 1', 12.5, LIM, 'bold', 'middle'))
    b.append(text(40, 388, 'so  sum(all shares) = d (mod phi)  for any number of operators', 14, AMB, 'bold'))
    b.append(box(640, 112, 420, 276, AMB, CARD, 14, 2.5)); b.append(text(660, 142, 'the attack with n_ops = 1', 15, AMB, 'bold'))
    b.append(text(660, 176, '1. the server holds 1 share, you hold 1', 12.5, INK)); b.append(text(660, 202, '2. ask for a partial decryption of enc_flag:', 12.5, INK))
    b.append(text(676, 224, 'partial = enc^server_share mod n', 12.5, CYA, 'bold'))
    b.append(text(660, 252, '3. multiply by your own share:', 12.5, INK)); b.append(text(676, 274, 'partial * enc^your_share mod n', 12.5, PNK, 'bold'))
    b.append(text(660, 302, '4. that is  enc^(s1+s2) = enc^d = the plaintext', 12.5, INK)); b.append(text(660, 328, '5. convert the number to bytes', 12.5, INK))
    b.append(box(660, 342, 380, 34, LIM, '#1a2a0a', 8, 2)); b.append(text(850, 364, 'the flag of the vault', 13, LIM, 'bold', 'middle'))
    b.append(box(40, 412, 1020, 62, RED, CARD, 12, 2.5))
    b.append(text(60, 440, 'fix: never give a user a share and also an oracle that uses the other share', 13.5, INK, 'bold'))
    b.append(text(60, 462, 'a threshold scheme needs a share that the other party does not control', 12.5, STEEL))
    return svg(W, H, '\n'.join(b))

def tide_stack():
    W, H = 1100, 520
    b = title('THE STACK, THE GADGET AND THE SHELLCODE', 'read 0x120 bytes into a 0x100 buffer, return into jmp rsi, run the code that sits at the start of the buffer')
    U = 900 / 0x108
    b.append(text(40, 118, 'handle_upload frame, low addresses to the left', 13.5, STEEL, 'bold'))
    b.append(box(40, 132, 0x100 * U, 60, CYA, CARD, 6, 2.5)); b.append(text(40 + 0x80 * U, 168, 'buffer  0x100 bytes   (rsi points here)', 14, CYA, 'bold', 'middle'))
    b.append(box(40 + 0x100 * U, 132, 8 * U + 60, 60, RED, '#2a1218', 6, 2.5, ' class="pulse"')); b.append(text(40 + 0x100 * U + 4 * U + 30, 168, 'ret', 14, RED, 'bold', 'middle'))
    b.append(text(40, 232, 'the payload, 0x108 bytes', 13.5, STEEL, 'bold'))
    b.append(box(40, 246, 81 * U, 60, LIM, '#16260a', 6, 2.5)); b.append(text(40 + 40 * U, 282, 'ORW code 81 B', 12.5, LIM, 'bold', 'middle'))
    b.append(box(40 + 81 * U, 246, (0x100 - 81) * U, 60, DIM, CARD, 6, 2.5)); b.append(text(40 + (81 + 0x100) / 2 * U, 282, '175 x NOP (0x90)', 13.5, STEEL, 'bold', 'middle'))
    b.append(box(40 + 0x100 * U, 246, 8 * U + 60, 60, AMB, '#2a1d0a', 6, 2.5)); b.append(text(40 + 0x100 * U + 4 * U + 30, 270, '8d 01 40', 11.5, AMB, 'bold', 'middle')); b.append(text(40 + 0x100 * U + 4 * U + 30, 290, '00 00 00 00 00', 9.5, AMB, 'bold', 'middle'))
    b.append('<path d="M%.1f,310 L%.1f,350 L700,350 L700,372" fill="none" stroke="%s" stroke-width="3" class="flow" marker-end="url(#arr)"/>' % (40 + 0x100 * U + 4 * U + 30, 40 + 0x100 * U + 4 * U + 30, AMB))
    b.append(box(440, 374, 520, 52, AMB, CARD, 12, 2.5)); b.append(text(700, 396, '0x40018d  _calibration_stub:  jmp rsi', 14, AMB, 'bold', 'middle')); b.append(text(700, 416, 'bytes ff e6, the gadget left in the firmware', 12, STEEL, 'normal', 'middle'))
    b.append('<path d="M440,400 L60,400 L60,310" fill="none" stroke="%s" stroke-width="3" class="flow" marker-end="url(#arr)"/>' % LIM)
    b.append(text(250, 390, 'rsi still points to the buffer', 12, LIM, 'bold', 'middle'))
    b.append(text(40, 470, 'open("/home/ctf/flag.txt")  ->  read  ->  write to fd 1  ->  exit', 13.5, INK, 'bold'))
    b.append(text(40, 494, 'fix: read at most the buffer size, a non-executable stack, no debug gadgets in production', 12.5, LIM, 'bold'))
    return svg(W, H, '\n'.join(b))

def heap_cage():
    W, H = 1100, 500
    b = title('24 BYTES OF PADDING, THEN A NEW FUNCTION POINTER', 'the note field holds 0x18 bytes, memcpy copies strlen(input): the pointer behind it is overwritten')
    U = 900 / 0x40
    parts = [('name  0x20', 0x20, CYA, '+0x00'), ('note  0x18', 0x18, AMB, '+0x20'), ('fn  8', 8, PNK, '+0x38')]
    x = 40
    for t, n, col, off in parts:
        w = n * U
        b.append(box(x, 118, w, 64, col, CARD, 6, 2.5)); b.append(text(x + w / 2, 156, t, 14.5, col, 'bold', 'middle')); b.append(text(x, 110, off, 11.5, STEEL, 'bold'))
        x += w
    b.append(text(40, 228, 'after the overflow', 13.5, STEEL, 'bold'))
    b.append(box(40, 240, 0x20 * U, 64, DIM, CARD, 6, 2)); b.append(text(40 + 0x10 * U, 278, 'name', 13.5, STEEL, 'bold', 'middle'))
    b.append(box(40 + 0x20 * U, 240, 0x18 * U, 64, RED, '#2a1218', 6, 2.5, ' class="pulse"')); b.append(text(40 + 0x20 * U + 0xc * U, 278, 'A x 24', 15, RED, 'bold', 'middle'))
    b.append(box(40 + 0x38 * U, 240, 8 * U, 64, LIM, '#16260a', 6, 2.5)); b.append(text(40 + 0x38 * U + 4 * U, 268, 'supervisor', 11, LIM, 'bold', 'middle')); b.append(text(40 + 0x38 * U + 4 * U, 288, '_panel', 11, LIM, 'bold', 'middle'))
    b.append(box(40, 336, 500, 138, CYA, CARD, 12, 2.5)); b.append(text(60, 366, 'defeating PIE with the leak', 14.5, CYA, 'bold'))
    b.append(text(60, 392, 'option 6 prints  Status Handler @ <address>', 12.5, INK)); b.append(text(60, 414, 'base = leak - offset of print_cage_status', 12.5, INK))
    b.append(text(60, 436, 'target = base + offset of supervisor_panel', 12.5, INK)); b.append(text(60, 458, 'real notes: leak - 0x1395 + 0x1436', 12.5, AMB, 'bold'))
    b.append(box(560, 336, 500, 138, PNK, CARD, 12, 2.5)); b.append(text(580, 366, 'why 6 bytes are enough', 14.5, PNK, 'bold'))
    b.append(text(580, 392, 'the address has two NUL bytes on top, strlen stops there', 12.5, INK)); b.append(text(580, 414, 'so memcpy copies 24 + 6 = 30 bytes', 12.5, INK))
    b.append(text(580, 436, 'the old pointer already has 00 00 on top', 12.5, INK)); b.append(text(580, 458, 'so the result is the full new address', 12.5, LIM, 'bold'))
    return svg(W, H, '\n'.join(b))

if __name__ == '__main__':
    for n, f in (('banner.svg', banner), ('attack-timeline.svg', attack_timeline), ('pohlig-hellman.svg', pohlig_hellman),
                 ('shamir-sum.svg', shamir_sum), ('tide-stack.svg', tide_stack), ('heap-cage.svg', heap_cage)):
        open(os.path.join(HERE, n), 'w', encoding='utf-8').write(f()); print('wrote', n)
