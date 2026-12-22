% Original, compact numeric style for this preprint. Citation order.
% A journal reference links to its DOI. The eprint link is separate.
ENTRY { author title journal volume pages year doi eprint note } {} {}
INTEGERS { i n }
FUNCTION {authors}
{ #1 'i := author num.names$ 'n :=
  { i n #1 + < }
  { i #1 >
      { i n = { " and " } { ", " } if$ write$ }
      'skip$ if$
    author i "{f.~}{vv~}{ll}{, jj}" format.name$ write$
    i #1 + 'i :=
  } while$
}
FUNCTION {reference}
{ newline$ "\bibitem{" cite$ * "}" * write$ newline$
  authors ", " write$ newline$
  "\emph{" title * "}" * write$
  journal empty$
    'skip$
    { ", " write$ newline$
      doi empty$ 'skip$ { "\href{https://doi.org/" doi * "}{" * write$ } if$
      journal " \textbf{" * volume * "} (" * year * ") " * pages * write$
      doi empty$ 'skip$ { "}" write$ } if$
    } if$
  note empty$ 'skip$ { ", " note * write$ } if$
  eprint empty$ 'skip$
    { " " write$ newline$
      "\mbox{[\href{https://arxiv.org/abs/" eprint * "}{arXiv:" * eprint * "}]}" * write$
    } if$
  "." write$ newline$
}
FUNCTION {begin} { "\begin{thebibliography}{99}" write$ newline$ }
FUNCTION {end} { "\end{thebibliography}" write$ newline$ }
FUNCTION {article} {reference}
FUNCTION {misc} {reference}
FUNCTION {default.type} {reference}
READ
EXECUTE {begin}
ITERATE {call.type$}
EXECUTE {end}
