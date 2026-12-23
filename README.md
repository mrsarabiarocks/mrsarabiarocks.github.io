# MrsArabiaRocks.com

Website for Michaela Arabia, The Balanced Teach (@middle_teacher_syndrome).

- `index.html` is the live page. `covers/` holds product images.
- `_source/` holds the files the page is built from. All products, links, and videos live in `_source/content.py`.

## Free Claude Guide page
- Lives at /free-claude-guide/. Built by `python3 _source/guide.py .` (content is in the lists at the top of guide.py). The email signup box is turned off for now (see waitlist() in guide.py).

## Learn Claude in 10 Days page
- Lives at /learn-claude-in-10-days/. Words are in `_source/v2/learn-claude.html`; build with `python3 _source/v2/learn_page.py`. Put a Kit form number in KIT_FORM_ID there to turn on the email box.
