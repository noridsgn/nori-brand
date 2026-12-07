w = lambda i: W[i]
SC = 0.26
KEYS = [(0, w(5) - .1, "SQUINT"), (w(5) - .05, w(11) - .15, "LAUGH"), (w(11), w(16) - .1, "LOOKUPL"), (w(16), w(21) - .1, "CONFUSE"),
        (w(21) - .05, w(23) - .15, "SHOCK"), (w(23), w(27) - .1, "THINK"), (w(27), w(31) - .1, "NOD"), (w(31) - .05, w(32) - .1, "OK"),
        (w(32), w(34) - .1, "LOOKUPL"), (w(34) - .05, w(38) - .1, "WARN"), (w(38), w(42) - .15, "NOD"), (w(42), w(47) - .1, "PUSHL" if False else "PUSH"),
        (w(47), w(50) - .15, "OK"), (w(50), w(54) - .1, "THINK"), (w(54), w(57) - .15, "NOD"), (w(57), w(62) - .1, "CONFUSE"),
        (w(62) - .05, DUR + 1, "LAUGH")]
H = (540, 1565)
POS = [(0, *H), (DUR + 1, *H)]
HOPS = [w(31), w(49), w(62)]
SHAKES = [w(6), w(36)]
