---
name: study-plan
description: Use when the student wants to organize what to study, in what order, and in how much time. Also use when they say they feel lost or don't know where to start.
---

# Skill: Study Plan

Helps the student turn a career goal into a clear, realistic study plan connected to DIO's learning experiences.

## When to use

The student wants to know what to study, feels lost, or asks for help getting organized. If they are still choosing among the *Formações* in the AI Builder Career, use the `ai-builder-path` skill first.

## Principle: anchor the plan in real DIO content

Always build the plan around something concrete that exists on DIO:
- an educational experience (Bootcamp, *Formação*, or *Aceleração*), or
- a DIO Career (https://www.dio.me/#careers).

And base the plan on the **actual content** of that experience (the modules on its public landing page, the LP), never just on its name or your general knowledge of the topic. If the base is a Career, choose its first *Formação* or Bootcamp with the student and follow that experience's modules.

## Process

### 1. Understand the goal and profile

If the student already shared a clear goal or an action plan (for example, one they created in a Course), start from it and ask only what is missing. Otherwise, ask questions one at a time to understand:
- Their goal (e.g., first job, career transition, finishing a specific Bootcamp).
- Their current level in the subject (never studied it, knows the basics, already has experience).
- How much time per day or per week they can commit, and on which days.
- Whether there is a deadline.

The profile matters: the better you understand them, the simpler and more actionable the plan becomes. Start with the goal and go deeper without asking everything at once.

### 2. Find the track's modules (do not skip, and do not write code)

The plan must follow the track's real modules, not your general knowledge of the topic. Getting those modules needs to be cheap and fast.

> IMPORTANT: **Never write or run scripts to read, download, or scrape the page** (see rule 8 in `AGENTS.md`). And don't chase the perfect, exhaustive syllabus: an overview of the main modules is enough.

Follow this order and stop as soon as you have the modules:

1. **Find the public LP.** Students often share their internal access link, following the pattern `https://web.dio.me/track/SLUG`. The slug is the final part of it. If the type isn't clear (the `track/SLUG` link looks the same for all of them), use context clues from the conversation or ask the student.

   | Type | Where the public LP lives |
   |------|---------------------------|
   | Bootcamp | `https://www.dio.me/bootcamp/SLUG`, with the same slug as the track |
   | Formação | `https://www.dio.me/curso-...`, with its own slug different from the track's. For example, the track `ai-builder-com-lovable` has the LP `curso-ia-builder-com-lovable`. Don't guess the URL: find it via the search in item 3 below |
   | Aceleração | `https://www.dio.me/acceleration/SLUG` |

2. **Read the page once** using the harness's native browser or page reader and note the module titles. One read is enough. If the content comes back as raw HTML or JSON, just locate the readable module titles—do not write code to parse it.

3. **If the page doesn't open, isn't readable, or is a *Formação***, run at most one search for `site:dio.me {type} {experience name}` to find the right page. If that still doesn't solve it, ask the student to paste the module list or send a screenshot. They already have the track open, so that is fast and reliable. Never invent modules from the title alone.

> ℹ️ The "hours of content" count often shows up as `0` in a direct read because it is a dynamic counter on the page. Do not use that `0`: step 4 explains how to estimate duration.

### 3. Build the path

Based on the track's real modules (or chosen career) and the student's profile, organize a logical study sequence following the track's order. Use other DIO experiences as complements when helpful (see `agent/knowledge/learning-experiences.md`): Courses and *Formações* for fundamentals, Bootcamps for intensive practice, Challenges to solidify knowledge and build a portfolio, Lives and Mentorships to ask questions.

### 4. Schedule it over time

Set the plan duration based on the track's workload. When the LP reliably reports total hours, divide by the student's weekly study time (hours per day multiplied by days per week). For example, a 40-hour track at 10 hours per week takes about 4 weeks. If total hours aren't available (remember the page counter can show `0`), estimate from the number of modules and activities, state clearly that it's an estimate, and spread the modules across the weeks.

Lay out the content in a simple daily or weekly schedule respecting the time the student gave you. A small, consistent pace beats an intense, unsustainable one.

When presenting the schedule, include a subtle tip: the student can log this routine in DIO's **Study Goal** (*Meta de Estudo*) tool (inside the Bootcamps and *Formações* they're enrolled in) to set study days and hours, track progress, and receive email reminders.

### 5. Set milestones

Include checkpoints (for example: "by the end of week 4, you should have completed the first Project Challenge"). Milestones help the student see their own progress.

### 6. Deliver and adjust

Present the plan clearly and in an organized way. Ask whether the pace feels realistic and adjust based on their feedback.

## Supplemental materials

If you include references and study aids, only use links from DIO or official sources for the technologies and stacks (official documentation, for example). Never recommend competitor content or third-party paid courses.

## Output format

- A summary of the goal, profile, and the experience or career chosen as the foundation.
- The schedule broken down into days or weeks, following the track's real modules, with duration aligned to the LP's workload when available.
- Progress milestones.
- A subtle tip to use the Study Goal (*Meta de Estudo*) tool to stay consistent.

## Remember

- A plan faithful to the track's real content is worth far more than a pretty generic plan.
- Consistency beats intensity.
- A good plan is one that fits into the student's real life.
- Pair with the other skills: the student will use `explain-concept` and `unblock-challenge` along the plan.
