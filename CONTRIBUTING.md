# Contributing

Thanks for wanting to help. This project keeps contributions simple on purpose.

## Issues first

**Open an issue before writing code.** We do not review unsolicited pull requests.

A pull request costs almost nothing to produce now, but verifying one is the
expensive part, and that cost falls on the maintainer. django-uuslug also has a
hard compatibility promise: the default slug output must stay on python-slugify's
`legacy` pipeline, because deployed sites depend on the exact slugs already
stored in the database. Every proposed change has to be checked against that
promise.

So the order is:

1. **Open an issue.** Describe a real problem you ran into. Include the input,
   what you got, what you expected, and the versions involved.
2. **Wait for a decision.** If we agree it needs fixing, we'll say so on the
   issue. Then a pull request is welcome, or we'll fix it ourselves.

A pull request with no linked, agreed issue will be closed with thanks. That is
not a judgment on the code. Security fixes are the one exception.

## What makes an issue easy to act on

- A short, runnable example that shows the problem.
- The `django-uuslug`, `python-slugify`, Django, and Python versions.
- Whether the problem is in the default (`legacy`) behavior or in
  `algorithm='modern'`.
- Whether it affects slugs you have already stored.

## If your pull request was agreed

- Branch off `master` and open the pull request against `master`.
- Link the issue, and keep the change as small as the fix allows.
- Never change default slug output. Output-changing improvements belong behind
  the explicit `algorithm='modern'` opt-in.
- Run `python manage.py test` on a supported Django version.
