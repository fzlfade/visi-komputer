"""Alat bantu pelabelan potongan pelari.

Pakai (dari folder Tugas Akhir):
    python label_tool.py                      # label data train di labels.csv
    python label_tool.py --split val          # lanjut val, lalu --split test
    python label_tool.py --file labels_cek_orang1.csv --sample 50   # cek kesepakatan
    python label_tool.py --compare labels_cek_orang1.csv labels_cek_orang2.csv
    python label_tool.py --box                # gambar kotak BIB di boxes.csv (150 potongan)
Lalu buka http://localhost:8765 di browser.
"""
import argparse
import csv
import json
import os
import random
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CROPS = ROOT / 'data' / 'crops'
RAW = ROOT / 'data' / 'raw'
META = ROOT / 'crops.csv'
LABELS = ('terbaca', 'tidak_terbaca', 'buang')
FIELDS = ['crop_id', 'label', 'catatan']
BOX_FIELDS = ['crop_id', 'bib']   # bib: "x1 y1 x2 y2" (piksel potongan), "none" = tidak ada BIB, kosong = belum
BOX_QUOTA = {'train': 100, 'val': 30, 'test': 20}   # dibagi rata terbaca / tidak_terbaca


def read_csv(path):
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def write_csv(path, rows, fields=FIELDS):
    tmp = path.with_suffix('.tmp')
    with open(tmp, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fields)
        w.writeheader()
        w.writerows({k: r.get(k, '') for k in fields} for r in rows)
    os.replace(tmp, path)   # atomik: file lama tetap utuh kalau proses mati saat menulis


def pick_box_crops(meta):
    labels = {r['crop_id']: r['label'] for r in read_csv(ROOT / 'labels.csv')}
    rng, out = random.Random(42), []
    for split, n in BOX_QUOTA.items():
        for lab in ('terbaca', 'tidak_terbaca'):
            pool = sorted(c for c in meta if meta[c]['split'] == split and labels.get(c) == lab)
            out += rng.sample(pool, min(n // 2, len(pool)))
    return sorted(out), labels


def parse_bib(bib, w, h):
    """Validasi kolom bib, kembalikan bentuk normalnya atau lempar ValueError."""
    if bib in ('', 'none'):
        return bib
    x1, y1, x2, y2 = (int(v) for v in bib.split())
    if not (0 <= x1 < x2 <= w and 0 <= y1 < y2 <= h):
        raise ValueError(f'kotak {bib} di luar potongan {w}x{h}')
    return f'{x1} {y1} {x2} {y2}'


def compare(a, b):
    la = {r['crop_id']: r['label'] for r in read_csv(a)}
    lb = {r['crop_id']: r['label'] for r in read_csv(b)}
    both = [c for c in la if la[c] and lb.get(c)]
    if not both:
        sys.exit('Belum ada potongan yang dilabel di kedua file.')
    diff = [c for c in both if la[c] != lb[c]]
    print(f'{len(both)} potongan dibandingkan, sepakat {100 * (len(both) - len(diff)) / len(both):.1f}%')
    for c in diff:
        print(f'  {c}: {la[c]} vs {lb[c]}')


def main():
    ap = argparse.ArgumentParser(description='Alat bantu label potongan pelari')
    ap.add_argument('--file', default='labels.csv', help='file label (default labels.csv)')
    ap.add_argument('--split', default='train', choices=['train', 'val', 'test', 'all'],
                    help='split yang ditampilkan (default train)')
    ap.add_argument('--sample', type=int, help='buat file baru berisi N potongan acak (seed 42) untuk cek kesepakatan')
    ap.add_argument('--compare', nargs=2, metavar=('A', 'B'), help='hitung kesepakatan dua file label')
    ap.add_argument('--box', action='store_true', help='mode gambar kotak BIB (file default boxes.csv)')
    ap.add_argument('--port', type=int, default=8765)
    args = ap.parse_args()

    if args.compare:
        compare(*(ROOT / p for p in args.compare))
        return
    if not META.exists():
        sys.exit('crops.csv belum ada. Jalankan bagian 0 di tugas.ipynb dulu.')

    meta = {r['crop_id']: r for r in read_csv(META)}
    if args.box:
        return box_mode(args, meta)
    path = ROOT / args.file
    if not path.exists():
        ids = sorted(meta)
        if args.sample:
            ids = sorted(random.Random(42).sample(ids, args.sample))
        write_csv(path, [{'crop_id': i} for i in ids])
        print('File baru dibuat:', path.name)
    elif args.sample:
        print(f'{path.name} sudah ada, --sample diabaikan.')

    rows = read_csv(path)
    unknown = [r['crop_id'] for r in rows if r['crop_id'] not in meta]
    if unknown:
        sys.exit(f'{len(unknown)} crop_id di {path.name} tidak ada di crops.csv '
                 f'(contoh {unknown[0]}). Potongan dibuat ulang dengan parameter lain?')
    by_id = {r['crop_id']: r for r in rows}
    if args.sample:
        shown = list(by_id)   # file cek kesepakatan: tampilkan semua isinya
    else:
        shown = [i for i in by_id if args.split == 'all' or meta[i]['split'] == args.split]

    def api_get():
        data = [{**by_id[i], **{k: meta[i][k] for k in ('photo', 'x1', 'y1', 'x2', 'y2', 'h', 'touches_edge')}}
                for i in shown]
        return {'file': path.name, 'split': args.split, 'rows': data}

    def api_post(body):
        cid, label = body['crop_id'], body.get('label', '')
        note = ' '.join(str(body.get('catatan', '')).split())
        if cid not in by_id or label not in ('',) + LABELS:
            raise ValueError('crop_id atau label tidak valid')
        old = dict(by_id[cid])
        by_id[cid].update(label=label, catatan=note)
        try:
            write_csv(path, rows)
        except PermissionError:
            by_id[cid].update(old)
            raise

    server = make_server(args.port, PAGE, api_get, api_post, meta, path.name)
    print(f'{len(shown)} potongan ({args.split if not args.sample else "cek kesepakatan"}) dari {path.name}')
    print(f'Buka http://localhost:{args.port}  (Ctrl+C untuk berhenti; label tersimpan tiap kali dipilih)')
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


def make_server(port, page, api_get, api_post, meta, fname):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def send(self, code, body, ctype):
            self.send_response(code)
            self.send_header('Content-Type', ctype)
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Cache-Control', 'max-age=3600' if ctype == 'image/jpeg' else 'no-store')
            self.end_headers()
            self.wfile.write(body)

        def send_json(self, code, obj):
            self.send(code, json.dumps(obj).encode(), 'application/json')

        def send_file(self, file):
            if file.exists():
                self.send(200, file.read_bytes(), 'image/jpeg')
            else:
                self.send(404, b'not found', 'text/plain')

        def do_GET(self):
            route, _, arg = self.path.partition('?')[0].lstrip('/').partition('/')
            if route == '':
                self.send(200, page.encode(), 'text/html; charset=utf-8')
            elif route == 'api':
                self.send_json(200, api_get())
            elif route == 'crop' and arg in meta:   # hanya id yang dikenal, tidak ada akses path bebas
                self.send_file(CROPS / f'{arg}.jpg')
            elif route == 'photo' and arg in meta:
                self.send_file(RAW / meta[arg]['photo'])
            else:
                self.send(404, b'not found', 'text/plain')

        def do_POST(self):
            try:
                api_post(json.loads(self.rfile.read(int(self.headers.get('Content-Length', 0)))))
            except PermissionError:
                return self.send_json(409, {'error': f'{fname} sedang dibuka program lain (Excel?). Tutup dulu.'})
            except (ValueError, KeyError, TypeError) as e:
                return self.send_json(400, {'error': str(e)})
            self.send_json(200, {'ok': True})

    HTTPServer.allow_reuse_address = os.name != 'nt'   # di Windows, reuse membuat dua instance diam-diam berbagi port
    try:
        return HTTPServer(('127.0.0.1', port), Handler)   # satu thread: simpanan diproses berurutan
    except OSError:
        sys.exit(f'Port {port} sedang dipakai (alat ini sudah jalan?). Tutup yang lama atau pakai --port lain.')


def box_mode(args, meta):
    path = ROOT / ('boxes.csv' if args.file == 'labels.csv' else args.file)
    ids, labels = pick_box_crops(meta)
    if not path.exists():
        write_csv(path, [{'crop_id': i} for i in ids], BOX_FIELDS)
        print('File baru dibuat:', path.name)
    rows = read_csv(path)
    by_id = {r['crop_id']: r for r in rows}
    if any(c not in meta for c in by_id):
        sys.exit(f'Ada crop_id di {path.name} yang tidak ada di crops.csv. Potongan dibuat ulang?')

    def api_get():
        data = [{**r, 'label': labels.get(r['crop_id'], ''), 'split': meta[r['crop_id']]['split'],
                 'w': meta[r['crop_id']]['w'], 'h': meta[r['crop_id']]['h']} for r in rows]
        return {'file': path.name, 'rows': data}

    def api_post(body):
        cid = body['crop_id']
        if cid not in by_id:
            raise ValueError('crop_id tidak valid')
        bib = parse_bib(str(body.get('bib', '')), int(meta[cid]['w']), int(meta[cid]['h']))
        old = by_id[cid]['bib']
        by_id[cid]['bib'] = bib
        try:
            write_csv(path, rows, BOX_FIELDS)
        except PermissionError:
            by_id[cid]['bib'] = old
            raise

    server = make_server(args.port, BOX_PAGE, api_get, api_post, meta, path.name)
    print(f'{len(rows)} potongan untuk anotasi kotak di {path.name}')
    print(f'Buka http://localhost:{args.port}  (Ctrl+C untuk berhenti; kotak tersimpan tiap kali digambar)')
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


PAGE = r"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><title>Label BIB</title>
<style>
  :root { --ink:#1b2430; --muted:#5b6675; --line:#d3d9e1; --ok:#1d7a46; --warn:#a15c00; --drop:#5b6675; }
  * { box-sizing:border-box; }
  body { margin:0; font:14px/1.45 "Segoe UI", system-ui, sans-serif; color:var(--ink); background:#f6f7f9; }
  header { display:flex; gap:16px; align-items:baseline; padding:10px 18px; background:#fff; border-bottom:1px solid var(--line); }
  header b { font-size:15px; }
  #progress { color:var(--muted); }
  #bar { height:4px; background:var(--line); } #bar i { display:block; height:100%; background:var(--ok); width:0; }
  main { display:grid; grid-template-columns:auto 300px; gap:20px; padding:16px 18px; align-items:start; }
  #cropbox { background:#fff; border:1px solid var(--line); padding:8px; display:flex; justify-content:center; min-width:280px; }
  #crop { height:min(72vh, 620px); max-width:60vw; object-fit:contain; }
  aside > * + * { margin-top:14px; }
  #cid { font:600 15px Consolas, monospace; }
  #meta { color:var(--muted); font-size:13px; }
  #edge { color:var(--warn); font-size:13px; }
  canvas { width:200px; border:1px solid var(--line); background:#fff; display:block; }
  .btns { display:grid; gap:6px; }
  .btns button { display:flex; justify-content:space-between; align-items:center; padding:9px 12px; font:inherit; text-align:left;
                 background:#fff; border:1.5px solid var(--line); border-radius:6px; cursor:pointer; }
  .btns button kbd { font:12px Consolas, monospace; color:var(--muted); border:1px solid var(--line); border-radius:3px; padding:0 5px; }
  .btns button.on[data-l="terbaca"] { border-color:var(--ok); background:#e8f4ec; }
  .btns button.on[data-l="tidak_terbaca"] { border-color:var(--warn); background:#fbf0e1; }
  .btns button.on[data-l="buang"] { border-color:var(--drop); background:#eceef1; }
  label { display:block; font-size:13px; color:var(--muted); margin-bottom:3px; }
  input { width:100%; padding:7px 9px; font:inherit; border:1px solid var(--line); border-radius:6px; }
  .nav { display:flex; gap:6px; } .nav button { flex:1; padding:6px; font:inherit; background:#fff; border:1px solid var(--line); border-radius:6px; cursor:pointer; }
  #keys { font-size:12px; color:var(--muted); }
  #err { color:#b3261e; font-weight:600; min-height:1em; }
</style></head><body>
<header><b>Label BIB</b><span id="file"></span><span id="progress"></span></header>
<div id="bar"><i></i></div>
<main>
  <div id="cropbox"><img id="crop" alt="potongan pelari"></div>
  <aside>
    <div><div id="cid"></div><div id="meta"></div><div id="edge"></div></div>
    <div class="btns">
      <button data-l="terbaca">Terbaca <kbd>1</kbd></button>
      <button data-l="tidak_terbaca">Tidak terbaca <kbd>2</kbd></button>
      <button data-l="buang">Buang (bukan pelari / terpotong) <kbd>3</kbd></button>
    </div>
    <div><label for="note">Catatan (opsional, Enter untuk simpan)</label><input id="note" placeholder="misal: tertutup tangan"></div>
    <div class="nav"><button id="prev">&larr; Sebelumnya</button><button id="todo">Belum dilabel (U)</button><button id="next">Berikutnya &rarr;</button></div>
    <div id="err"></div>
    <div id="keys">1 / 2 / 3 pilih label lalu lanjut &middot; 0 hapus label &middot; &larr; &rarr; pindah &middot; C isi catatan &middot; U loncat ke yang belum dilabel</div>
    <canvas id="ctx" width="300" height="450" title="Posisi potongan di foto asli"></canvas>
  </aside>
</main>
<script>
let rows = [], i = 0;
const $ = s => document.querySelector(s);
const photo = new Image();

async function load() {
  const d = await (await fetch('/api')).json();
  rows = d.rows;
  $('#file').textContent = d.file + ' · ' + (d.split === 'all' ? 'semua split' : 'split ' + d.split);
  const t = rows.findIndex(r => !r.label);
  i = t < 0 ? 0 : t;
  show();
}

function show() {
  if (!rows.length) { $('#cid').textContent = 'Tidak ada potongan di split ini.'; return; }
  const r = rows[i];
  $('#crop').src = '/crop/' + r.crop_id;
  if (rows[i + 1]) new Image().src = '/crop/' + rows[i + 1].crop_id;
  $('#cid').textContent = r.crop_id;
  $('#meta').textContent = `${i + 1} dari ${rows.length} · ${r.photo} · tinggi ${r.h} px`;
  $('#edge').textContent = r.touches_edge === 'True' ? 'Menyentuh tepi foto, cek apakah badan terpotong.' : '';
  document.querySelectorAll('.btns button').forEach(b => b.classList.toggle('on', b.dataset.l === r.label));
  $('#note').value = r.catatan || '';
  photo.onload = () => {
    const c = $('#ctx'), g = c.getContext('2d'), s = c.width / photo.width;
    c.height = photo.height * s;
    g.drawImage(photo, 0, 0, c.width, c.height);
    g.lineWidth = 3; g.strokeStyle = '#ffd400';
    g.strokeRect(r.x1 * s, r.y1 * s, (r.x2 - r.x1) * s, (r.y2 - r.y1) * s);
  };
  photo.src = '/photo/' + r.crop_id;
  const done = rows.filter(x => x.label).length;
  const n = l => rows.filter(x => x.label === l).length;
  $('#progress').textContent = `${done} / ${rows.length} dilabel · terbaca ${n('terbaca')} · tidak terbaca ${n('tidak_terbaca')} · buang ${n('buang')}`;
  $('#bar i').style.width = (100 * done / rows.length) + '%';
}

async function save(label, catatan, advance) {
  // langsung pindah tanpa menunggu server supaya tombol cepat tidak menimpa potongan yang sama
  const k = i, r = rows[k], old = { label: r.label, catatan: r.catatan };
  r.label = label; r.catatan = catatan;
  if (advance && i < rows.length - 1) i++;
  show();
  const res = await fetch('/api', { method: 'POST', body: JSON.stringify({ crop_id: r.crop_id, label, catatan }) })
    .catch(() => ({ ok: false, json: async () => ({ error: 'Server mati. Jalankan lagi label_tool.py.' }) }));
  if (res.ok) { $('#err').textContent = ''; return; }
  const msg = (await res.json()).error;
  Object.assign(r, old); i = k; show();
  $('#err').textContent = 'Gagal simpan ' + r.crop_id + ': ' + msg;
}

const go = d => { i = Math.min(rows.length - 1, Math.max(0, i + d)); show(); };
const todo = () => { const t = rows.findIndex((r, k) => k > i && !r.label); const u = t < 0 ? rows.findIndex(r => !r.label) : t; if (u >= 0) { i = u; show(); } };

document.querySelectorAll('.btns button').forEach(b => b.onclick = () => save(b.dataset.l, $('#note').value, true));
$('#prev').onclick = () => go(-1); $('#next').onclick = () => go(1); $('#todo').onclick = todo;
$('#note').addEventListener('keydown', e => {
  if (e.key === 'Enter') { save(rows[i].label || '', $('#note').value, false); $('#note').blur(); }
  if (e.key === 'Escape') $('#note').blur();
});
document.addEventListener('keydown', e => {
  if (!rows.length || e.target.tagName === 'INPUT' || e.ctrlKey || e.metaKey || e.altKey) return;
  const map = { '1': 'terbaca', '2': 'tidak_terbaca', '3': 'buang' };
  if (map[e.key]) save(map[e.key], $('#note').value, true);
  else if (e.key === '0' || e.key === 'Backspace') save('', $('#note').value, false);
  else if (e.key === 'ArrowRight') go(1);
  else if (e.key === 'ArrowLeft') go(-1);
  else if (e.key === 'u' || e.key === 'U') todo();
  else if (e.key === 'c' || e.key === 'C') { e.preventDefault(); $('#note').focus(); }
});
load();
</script></body></html>"""


BOX_PAGE = r"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><title>Kotak BIB</title>
<style>
  :root { --ink:#1b2430; --muted:#5b6675; --line:#d3d9e1; --ok:#1d7a46; --warn:#a15c00; }
  * { box-sizing:border-box; }
  body { margin:0; font:14px/1.45 "Segoe UI", system-ui, sans-serif; color:var(--ink); background:#f6f7f9; }
  header { display:flex; gap:16px; align-items:baseline; padding:10px 18px; background:#fff; border-bottom:1px solid var(--line); }
  header b { font-size:15px; }
  #progress { color:var(--muted); }
  #bar { height:4px; background:var(--line); } #bar i { display:block; height:100%; background:var(--ok); width:0; }
  main { display:grid; grid-template-columns:auto 320px; gap:20px; padding:16px 18px; align-items:start; }
  #stage { background:#fff; border:1px solid var(--line); padding:8px; display:flex; justify-content:center; min-width:280px; }
  #cv { cursor:crosshair; display:block; }
  aside > * + * { margin-top:14px; }
  #cid { font:600 15px Consolas, monospace; }
  #meta { color:var(--muted); font-size:13px; }
  #state { font-weight:600; }
  #state.ok { color:var(--ok); } #state.none { color:var(--warn); }
  .rule { background:#fff; border:1px solid var(--line); padding:9px 11px; font-size:13px; }
  .rule p { margin:0 0 6px; } .rule p:last-child { margin:0; }
  .nav { display:flex; gap:6px; } .nav button { flex:1; padding:7px; font:inherit; background:#fff; border:1px solid var(--line); border-radius:6px; cursor:pointer; }
  #keys { font-size:12px; color:var(--muted); }
  #err { color:#b3261e; font-weight:600; min-height:1em; }
</style></head><body>
<header><b>Kotak BIB</b><span id="file"></span><span id="progress"></span></header>
<div id="bar"><i></i></div>
<main>
  <div id="stage"><canvas id="cv"></canvas></div>
  <aside>
    <div><div id="cid"></div><div id="meta"></div><div id="state"></div></div>
    <div class="rule">
      <p><b>Seret mouse</b> mengelilingi kertas BIB milik <b>pelari utama</b> (yang jadi pusat potongan). Kotak mepet ke tepi bagian kertas yang terlihat, termasuk BIB yang tidak terbaca.</p>
      <p>Kalau kertas BIB pelari utama tidak terlihat sama sekali, tekan <b>N</b>.</p>
      <p>Kotak langsung tersimpan saat mouse dilepas. Seret lagi untuk mengganti.</p>
    </div>
    <div class="nav"><button id="prev">&larr; Sebelumnya</button><button id="todo">Belum (U)</button><button id="next">Berikutnya &rarr;</button></div>
    <div id="err"></div>
    <div id="keys">Spasi / &rarr; berikutnya &middot; &larr; sebelumnya &middot; N tidak ada BIB, lalu lanjut &middot; 0 hapus &middot; U loncat ke yang belum</div>
  </aside>
</main>
<script>
let rows = [], i = 0, img = new Image(), scale = 1, drag = null;
const $ = s => document.querySelector(s), cv = $('#cv'), g = cv.getContext('2d');

async function load() {
  const d = await (await fetch('/api')).json();
  rows = d.rows; $('#file').textContent = d.file;
  const t = rows.findIndex(r => !r.bib); i = t < 0 ? 0 : t; show();
}

function draw(tmp) {
  g.drawImage(img, 0, 0, cv.width, cv.height);
  const b = tmp || (rows[i].bib && rows[i].bib !== 'none' ? rows[i].bib.split(' ').map(Number) : null);
  if (!b) return;
  g.lineWidth = 2; g.strokeStyle = tmp ? '#ffd400' : '#00e05a';
  g.strokeRect(b[0] * scale, b[1] * scale, (b[2] - b[0]) * scale, (b[3] - b[1]) * scale);
}

function fit() {
  if (!img.width) return;
  const H = Math.max(window.innerHeight, 500), W = Math.max(window.innerWidth, 800);   // pane tersembunyi bisa melapor 0
  scale = Math.min(H * 0.78 / img.height, W * 0.55 / img.width);
  cv.width = Math.round(img.width * scale); cv.height = Math.round(img.height * scale);
  g.imageSmoothingQuality = 'high'; draw();
}
window.addEventListener('resize', fit);

function show() {
  const r = rows[i];
  img.onload = fit;
  img.src = '/crop/' + r.crop_id;
  if (rows[i + 1]) new Image().src = '/crop/' + rows[i + 1].crop_id;
  $('#cid').textContent = r.crop_id;
  $('#meta').textContent = `${i + 1} dari ${rows.length} · split ${r.split} · label ${r.label}`;
  const st = $('#state');
  st.className = r.bib === 'none' ? 'none' : r.bib ? 'ok' : '';
  st.textContent = r.bib === 'none' ? 'Ditandai: tidak ada BIB' : r.bib ? 'Kotak tersimpan' : 'Belum dianotasi';
  const done = rows.filter(x => x.bib).length;
  $('#progress').textContent = `${done} / ${rows.length} selesai · ${rows.filter(x => x.bib === 'none').length} tanpa BIB`;
  $('#bar i').style.width = (100 * done / rows.length) + '%';
}

async function save(bib, advance) {
  const k = i, r = rows[k], old = r.bib;
  r.bib = bib;
  if (advance && i < rows.length - 1) i++;
  show();
  const res = await fetch('/api', { method: 'POST', body: JSON.stringify({ crop_id: r.crop_id, bib }) })
    .catch(() => ({ ok: false, json: async () => ({ error: 'Server mati. Jalankan lagi label_tool.py --box.' }) }));
  if (res.ok) { $('#err').textContent = ''; return; }
  const msg = (await res.json()).error;
  r.bib = old; i = k; show();
  $('#err').textContent = 'Gagal simpan ' + r.crop_id + ': ' + msg;
}

const pt = e => { const b = cv.getBoundingClientRect();
  return [Math.min(img.width, Math.max(0, (e.clientX - b.left) / scale)), Math.min(img.height, Math.max(0, (e.clientY - b.top) / scale))]; };
const box = (a, b) => [Math.floor(Math.min(a[0], b[0])), Math.floor(Math.min(a[1], b[1])), Math.ceil(Math.max(a[0], b[0])), Math.ceil(Math.max(a[1], b[1]))];
cv.addEventListener('mousedown', e => { drag = pt(e); });
window.addEventListener('mousemove', e => { if (drag) draw(box(drag, pt(e))); });
window.addEventListener('mouseup', e => {
  if (!drag) return;
  const b = box(drag, pt(e)); drag = null;
  if (b[2] - b[0] < 4 || b[3] - b[1] < 4) { draw(); return; }   // klik tanpa seret, abaikan
  save(b.join(' '), false);
});

const go = d => { i = Math.min(rows.length - 1, Math.max(0, i + d)); show(); };
const todo = () => { const t = rows.findIndex((r, k) => k > i && !r.bib); const u = t < 0 ? rows.findIndex(r => !r.bib) : t; if (u >= 0) { i = u; show(); } };
$('#prev').onclick = () => go(-1); $('#next').onclick = () => go(1); $('#todo').onclick = todo;
document.addEventListener('keydown', e => {
  if (!rows.length || e.ctrlKey || e.metaKey || e.altKey) return;
  if (e.key === ' ' || e.key === 'ArrowRight') { e.preventDefault(); go(1); }
  else if (e.key === 'ArrowLeft') go(-1);
  else if (e.key === 'n' || e.key === 'N') save('none', true);
  else if (e.key === '0' || e.key === 'Backspace') save('', false);
  else if (e.key === 'u' || e.key === 'U') todo();
});
load();
</script></body></html>"""

if __name__ == '__main__':
    main()
