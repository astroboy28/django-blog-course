# Module 21 — October 29 (3 hours)

**Part of:** Screen Consolidation, Bug Fixes, UI Improvements, Presentations & Reviews

[⬅ Back to course overview](../README.md)

---

## Session 21 · October 29 (3 hours)

### Part A: Peer QA testing (90 minutes)

Pair up with a classmate (different pairing than Session 15, if possible, for fresh eyes). Test EACH OTHER's projects against this shared checklist — one person drives (clicks through their OWN app while their partner watches and calls out issues), then swap:

- [ ] Register a brand new account, confirm auto-login works
- [ ] Log out, log back in
- [ ] Create a post WITH an image — confirm it displays correctly on both list and detail pages
- [ ] Create a post WITHOUT an image — confirm the gray placeholder shows cleanly, nothing looks broken
- [ ] Try creating a post with a 3-character title — confirm the validation error shows clearly
- [ ] Edit one of your own posts — confirm changes save and redirect correctly
- [ ] Try to access another user's edit URL directly — confirm you get a proper, styled 403 page
- [ ] Delete a post — confirm the confirmation step works, and the post + its image are both really gone
- [ ] Browse past page 1 using pagination — confirm it works and stays on the right filtered/searched view if applicable
- [ ] Use the search box and category filter — confirm results are accurate
- [ ] Shrink the browser to mobile width — confirm nothing overlaps or overflows badly
- [ ] Open the browser console (DevTools → Console tab) — confirm there are no red JavaScript errors on any page
- [ ] Visit a nonsense URL like `/this-does-not-exist/` — confirm the custom 404 page shows, styled consistently with the rest of the site

### Part B: Fix session (60 minutes)

Using the issues your partner found, fix as many as you can, with the instructor circulating to help with anything tricky. Prioritize anything that breaks a CORE flow (registration, creating a post, viewing a post) over smaller cosmetic issues if time runs short.

### Part C: Presentation dry run (30 minutes)

Using your Session 20 README as an outline, each student gets 3–4 minutes to practice presenting their app live to the room (or to a small group, if the class is large, to save time). The instructor gives brief feedback focused on PACING and CLARITY of the walkthrough — not code quality, which has already been addressed throughout the course.

**End-of-session commit & push to GitHub:**

> 💻 **TYPE THIS** (in VS Code's integrated terminal — or use the Source Control panel, both explained in Session 1)
> ```
> git add .
> git commit -m "Fix bugs found during peer QA; ready for final presentation"
> git push
> ```

---

---
*Full code for this session is in [`solution/`](./solution/).*