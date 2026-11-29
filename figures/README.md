# Reading the folds

![Input-labelled tent iterates and their exact hidden projections](guide.gif)

The input lift is (x,0). The first layer sends (s,0) to (2s,max(0,2s−1)); the second sends (u,v) to (max(0,u−2v),0). One block traverses the horizontal segment out and back. A second block repeats that journey twice; at four blocks the input parametrizes sixteen monotone pieces. The hidden projection after each full block is exactly [0,1]×{0}.

The left view plots (x,h₁,h₂), carrying the original input as a third visual coordinate. The network itself only carries (h₁,h₂). The right view projects out x and merges overlaps. Odd layers display a bend of two straight segments and even layers display one segment. The polylines use the exact dyadic breakpoints of this example.

Save [the self-contained viewer](explore.html) and open it locally to move between hidden layers and rotate the left plot. To rebuild the GIF and viewer, use Python with Pillow and run `python3 make_guide.py --font /path/to/font.ttf` here. The proof in the paper applies to arbitrary rational width-two layers.
