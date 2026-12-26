---
name: ui-rules
description: Josh's rules for what goes on a page of the Grouse and SISU websites and what comes off it. Use before building, changing or reviewing any page, section, card, table, form, button, label, heading or caption on either site, and before shipping one.
---

# UI rules for the websites

Josh sent these on 26 December 2026 and they were applied to every page of both sites. His list as he wrote it is in [josh-list.md](josh-list.md). It was written for software; this file is how it works on a website, where a stranger decides whether to come in and Google reads the page. The look is in `.claude/DESIGN.md` and the voice in `.claude/VOICE.md`. This file is the same in both repos: change one, copy it to the other.

**Order of work.** Say what someone came to this page to find out or do. Put that first. Delete what repeats it. Look at a picture of the page, at 1440 and 390 wide, and delete again.

## Stays

1. **Every answer to a buyer's or parent's question:** what it is, who it's for, ages, days, times, price, where, what happens the first time, who coaches, how to stop or pause, questions, reviews, sources.
2. **Josh's and Ben's own words**, reviews, signed articles and legal pages. A sentence that repeats another on the page can go. New wording only in labels, plain headings, links and buttons.
3. **Prices, dates, times, phone, address, form fields and where a form sends, links, redirects, titles, descriptions, structured data.** Change one only because the fact changed.
4. **The brand's own devices:** Grouse's contour lines, trail, plates on the home page, compass and photo walk. SISU's stripe, planner and one orange word a heading. A picture or an icon that says something the words don't stays too: words and repeats go first. (Josh on the app's first pass, 26 December: it "removed a few things that made it more visually appealing".)
5. **Small labels in capitals, up to three words.** Anything longer is body text in sentence case.

## Goes

6. **A fact said twice on a page.** Keep the place where someone decides. A small table at the top gives one "From" price; the list of prices sits beside the choice. (Josh on SISU's Term 1, 26 December: "I don't think we needed to have all the prices listed in the small table".)
7. **A slogan as a section heading.** Say what the section is: "What you get", "Prices", "Questions". A plate or eyebrow over a heading goes, except where it's the page's name and the heading doesn't say it.
8. **01, 02, 03.** Steps in order can have 1, 2, 3 if the order needs saying. Reasons get none.
9. **A second filled button in view.** The header's booking button is outlined while the first screen is showing and filled after it. In a section, one filled button, the rest outlined or links, all one size. Several buttons that do the same thing become one.
10. **A box in a box**, a chip in a card, a bar down the side of anything, an orange tab on every card.
11. **Characters between words:** no middle dots, bars or slashes, in page titles too. Commas or columns.
12. **"Read more" on every card.** The whole card or row is the link, with one arrow you can see before pointing at it.
13. **Placeholders that repeat a label**, and hints that don't stop a mistake about money, dates or a child's details.
14. **Anything finished or closed**, and instructions for using the page ("Swipe for more").

## Layout

15. What the page is for is on the first screen at 1440 by 900 and on a phone.
16. Related things close, groups apart. Two of the same kind (coaches, prices, options) look the same and end at the same height, unless one is the recommended choice.
17. Nothing moves when a page loads, a question opens or the header changes. Nothing runs sideways at 320.
18. Text runs at least 16px; keyboard focus shows; reduced motion is respected.

## Clean up

A section's styles, anchors and script go with it, and links from other pages get a new target.

## Check before shipping

1. `python3 .claude/skills/ui-rules/scripts/facts.py <built site before> <built site after>` lists every price, date, time, link, form field, heading and title a page lost or gained. Have a reason for every line.
2. Pictures of each changed page at 1440 and 390, beside the page as it was. Josh sees them before a big change goes live.
3. The menu, the questions, the links and any form step you touched, with a mouse, a finger and the keyboard.
