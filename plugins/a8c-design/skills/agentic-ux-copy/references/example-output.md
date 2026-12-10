# Worked example — a settings screen, before and after

A calibration artifact: the same generated surface, before and after applying the skill. Use it to check your own output against.

## ❌ Before — the generated default

> **User Management**
> Manage your users. Welcome to your user management dashboard — everything you need to manage roles, permissions, and team members, all in one place. It's not just a settings page; it's a seamless experience that empowers you to unlock the full potential of your workspace.
>
> [Save Changes] [Elevate your workflow]
>
> *Empty state:* "Your journey begins here!"
> *Error:* "Something went wrong. Please try again later."

Four tells in one screen: prompt-parroting (the description restates the heading and the user's request), negative parallelism, puffery verbs, and an empty state that offers philosophy instead of an action. A designer would rewrite all of it by hand.

## ✅ After — written for the surface

> **Team members**
> Invite people and decide what each one can do. Changes apply the next time they sign in.
>
> [Invite someone] [Save changes]
>
> *Empty state:* "No team members yet. Invite your first teammate."
> *Error:* "That email is already on the team. Use a different address, or remove the existing member first."

What changed: the heading names the thing in the product's vocabulary; the description adds information the heading doesn't have (when changes apply); buttons name actions; the empty state offers the next action; the error names the constraint and one next step. Every line would survive a designer's review.

## The self-check that catches the difference

1. Does any description restate its heading or the user's prompt? → delete or add new information.
2. Any banlist word, phrase, or opener? → replace or delete (`scripts/lint_slop.py` catches these).
3. Any repeated title or shared sentence shape across the view? → rewrite for structural variety.
4. Any concrete verb on an abstract concept? → replace.
5. Empty states offer an action, not a philosophy? Errors name the constraint and one next step?
6. Would a designer believe a human wrote it?
