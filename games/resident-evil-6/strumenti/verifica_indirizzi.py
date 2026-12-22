#!/usr/bin/env python3
"""Ricava di nuovo gli indirizzi da BH6.exe e li confronta con quelli scritti nel sorgente.
Sola lettura. Uso: python verifica_indirizzi.py [percorso di BH6.exe]"""
import hashlib, os, re, struct, sys
EXE = sys.argv[1] if len(sys.argv) > 1 else r"C:\Program Files (x86)\Steam\steamapps\common\Resident Evil 6\BH6.exe"
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "re6vr", "src")
b = open(EXE, "rb").read()
u = lambda f, o: struct.unpack_from(f, b, o)[0]
pe = u("<I", 0x3C); opt = u("<H", pe + 20)
SEC = [struct.unpack_from("<IIII", b, pe + 24 + opt + 40 * i + 8) for i in range(u("<H", pe + 6))]
def off(va): return next(va - 0x400000 - v + r for _, v, n, r in SEC if v <= va - 0x400000 < v + n)
def va(o): return next((0x400000 + o - r + v for _, v, n, r in SEC if r <= o < r + n), None)
def find(raw): return [va(m.start()) for m in re.finditer(b"(?=" + re.escape(raw) + b")", b) if va(m.start())]
def one(h):
    r = find(bytes.fromhex(h)); assert len(r) == 1, (h, r); return r[0]
def d(a): return u("<I", off(a))
def cls(name):
    for x in find(name + b"\0"):
        for r in find(b"\x68" + struct.pack("<I", x)):
            if b[off(r) + 5] == 0xB9:
                getter = find(b"\xb8" + struct.pack("<I", d(r + 6)) + b"\xc3")
                assert len(getter) == 1
                t = find(struct.pack("<I", getter[0])); assert len(t) == 1
                return t[0] - 16
    raise SystemExit("classe non trovata: %r" % name)
view = one("568b7424088d41608d51705083c1505251 8bce e8".replace(" ", ""))
make = (view + 0x18 + u("<i", off(view) + 0x14)) & 0xFFFFFFFF
render = one("83ec1055578bf933ed"); end = one("5155568bf1578d8ea0000000")
assert b[off(render + 0xBC):off(render + 0xBC) + 2] == b"\x8b\x0d" == b[off(render + 0x28E):off(render + 0x28E) + 2]
bio = d(render + 0xBE); assert bio == d(render + 0x290)
assert b[off(end + 0x15D):off(end + 0x15D) + 2] == b"\x8b\x0d"
ctrl, biovt = cls(b"uCameraCtrl"), cls(b"sBioCamera")
assert d(ctrl + 4 * 18) == view
got = {"kGetViewMatrixRva": view - 0x400000, "kGetViewMatrixReturn": view + 0x18, "kMakeViewMatrixRva": make - 0x400000,
       "kRenderPhaseRva": render - 0x400000, "kGlobalBioCamera": bio, "kSRenderGlobal": d(end + 0x15F),
       "kOffDisplayCount": d(render + 0x276), "kVtableCtrl": ctrl, "kVtableBioCamera": biovt,
       "kPushOrgRva": one("538b5c240c578bf983fb08") - 0x400000, "kCameraWriteFnRva": d(biovt + 20) - 0x400000}
src = "".join(open(os.path.join(SRC, f), encoding="utf-8").read() for f in ("cam_steer.cpp", "cam_hook.cpp"))
hdr = open(os.path.join(SRC, "game_build.h"), encoding="utf-8").read()
bad = 0
for k, v in got.items():
    s = int(re.search(r"const unsigned %s = (0x[0-9A-Fa-f]+)u" % k, src)[1], 16); ok = s == v; bad += not ok
    print("%-22s exe=%08X sorgente=%08X %s" % (k, v, s, "OK" if ok else "DIVERSO"))
def array(n): return bytes(int(x, 16) for x in re.search(n + r"\[\d+\] = \{(.*?)\}", src, re.S)[1].replace("\n", " ").split(","))
for n, a in (("kGetViewMatrixHead", view), ("kMakeViewMatrixHead", make), ("kPushOrgHead", got["kPushOrgRva"] + 0x400000), ("kRenderPhaseHead", render)):
    h = array(n); ok = b[off(a):off(a) + len(h)] == h; bad += not ok; print("%-22s firma %s" % (n, "OK" if ok else "DIVERSA"))
for n, v in (("timestamp", "0x%08Xu" % u("<I", pe + 8)), ("SizeOfImage", "0x%08Xu" % u("<I", pe + 80)), ("SHA-256", hashlib.sha256(b).hexdigest().upper())):
    ok = v in hdr; bad += not ok; print("%-22s %s %s" % (n, v[:20], "OK" if ok else "DIVERSO"))
print("RISULTATO:", "tutto corrisponde" if not bad else "%d differenze" % bad); sys.exit(bool(bad))
