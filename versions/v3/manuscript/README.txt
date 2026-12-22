Four faces per die and exact support sizes for missing rankings
Haobo Ma and Wenlin Zhang (2026). CC BY 4.0.

Build with Tectonic 0.17.0 by running tectonic note.tex in this directory.
The bibliography and the links to the Lean declarations are in note.tex.
The Lean result gives the fifteen-label criterion with five faces per die.
The four-face bound and the minimum-size subsequences are proved in the text.

Run python3 check.py with Python 3.9 or later and assertions enabled.
The program uses exact fractions. For each profile on the denominator-20
simplex grid with XZY absent, it evaluates the three inequalities and
checks the weights, the reconstructed profile and the formula for the size
of every applicable construction. Of 10,626 profiles, 2,163 pass, distributed
as 5, 152, 612, 290 and 1,104 for sizes 3, 4, 5, 6 and 7 respectively.

It also enumerates all words containing each of X,Y,Z and allowing no
ascending YZX subsequence. At lengths 3 through 6, each letter occurrence
has weight 1 or 2 before normalization by letter. At lengths 7 through 9,
all occurrences have weight 1 before normalization. At least one constructed
word must embed in the input in its given order. The counts by length are
40, 432, 3,168, 19,648, 867, 2,307 and 5,891. These are finite examples.
The necessity and minimality arguments are in Theorem 2.
