# PersonaDistill.skill · Persona Distillation

> *"So, are you still applying for Fine Art?"*

**Eight months and counting, 37,000 messages, and countless beautiful memories.**

![License](https://img.shields.io/badge/License-MIT-blue)
![Language](https://img.shields.io/badge/Language-中文%20%7C%20English-blue)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)
![Framework](https://img.shields.io/badge/Framework-Agent%20Skill-purple)

When I came across this message again, I found myself lingering on one particular word: *still*.

The last time I asked her, she said she wanted to study Fine Art.

We talked about many things afterwards. Where to study, what her parents thought, and whether pursuing a subject she loved would eventually lead to a good career.

Some time later, I asked her the same question again.

[Try It Out](#try-it-out) · [User Guide](docs/getting-started.md) · [Privacy](#on-privacy) · [简体中文](README.md)

## Who Would You Like to Talk to Again?

It could be anyone.

- Someone you once loved.
- A friend you haven't spoken to in years.
- Someone who was part of your journey growing up.
- A version of yourself from another time.
- A fictional character.

**PersonaDistill.skill** transforms conversation histories that you are authorised to use into an interactive AI Persona Skill.

It draws upon the way someone used to speak to you, the experiences you shared, and the different answers they gave at different moments in time.

You can continue the conversation, or pause at any moment and ask:

*"What did they actually say about this back then?"*

## Back When We Talked About University Applications

The following excerpts are English translations of authentic WeChat messages selected from an organised historical conversation archive.

The two participants are referred to as **Me** and **Them**. University names, cities, and certain private details have been omitted.

### Talking About What to Study

> **Me** — What subject?
>
> **Them** — Fine Art (probably the least employable one lol

In a single sentence, she mentioned her preferred subject while casually joking about the very thing that worried her.

When the topic came up again, I asked a more specific question.

> **Me** — Are you applying for Fine Art?
>
> **Them** — Yeah<br>
> **Them** — But actually<br>
> **Them** — I might change my major

She explained that neither of her parents worked in the art world. Without connections in the industry, it would be difficult to start a career directly through artistic creation.

When we talked about what she wanted to do professionally, her messages arrived one after another.

> **Them** — What I really want to do is<br>
> **Them** — Work at an auction house<br>
> **Them** — Or art investment analysis

There was another sentence in that very same conversation.

> **Them** — I originally wanted to study finance

### Talking About Where to Study

On another occasion, she mentioned a different university.

Her parents thought it offered better value for money, while she had noticed that the city was home to quite a few auction houses.

> **Me** — So are you still applying for Fine Art?
>
> **Them** — I guess so<br>
> **Them** — Art History at most<br>
> **Them** — I don't want to study business

When it came to future employment, she was rather straightforward.

> **Them** — I'm more career-oriented<br>
> **Them** — Depends on where the return on investment is higher

Later, she sent another message.

> **Them** — Can I really get into a programme I love and find a good job afterwards?

### What If I Asked Again Today?

> Have you ever considered working in finance?

This is one of the questions I designed for the Persona Skill.

If the model were given nothing more than the statement *"She likes art,"* it could easily generate a negative answer on her behalf.

What I want instead is for the model to retrieve both of these historical statements:

> "I originally wanted to study finance."

And:

> "I don't want to study business."

The former describes a direction she had previously considered. The latter reflects her preference during a particular conversation about university applications.

**She could be interested in art investment analysis while still wanting to study Art History at university.**

I also want the model to distinguish whose opinions were whose.

It was her parents who believed that the university offered better value for money. She herself mentioned auction houses and cared about her future employment prospects.

As for where she eventually went, or what she ultimately chose to study, these conversations provide no definitive answer.

This is why I introduced **Cognitive Modelling** into PersonaDistill.

I want the model to remember who said each sentence, what question it was responding to, and what considerations existed at that particular moment.

Even when switching to a different language model, it should be able to return to the same historical conversation and retrieve her own words.

*This is a manually curated case study. The available samples contain approximate historical periods rather than individual message timestamps. The final question illustrates a design objective; date-specific retrieval and cross-model evaluation have not yet been conducted using these conversations.*

## Try It Out

You can start with the [fictional persona example](examples/fictional-persona/README.md) included in this repository.

It contains no authentic private conversation records and requires no API key.

```bash
python3 examples/fictional-persona/generated-skill/retrieval.py "你以后还是想学建筑吗" --as-of 2024-05-01T00:00:00Z
```

The example query means:

*"Do you still want to study architecture in the future?"*

This command retrieves historical statements and their corresponding evidence within the specified time boundary.

Before using your own materials, please ensure that you are authorised to use the conversation records, and refer to the [User Guide](docs/getting-started.md) to prepare your files.

## On Privacy

Only use materials for which you have appropriate authorisation.

Before publishing or sharing any generated materials, carefully review names, nicknames, educational institutions, cities, contact information, and shared personal experiences.

A Persona Skill models historical expressions. It does not represent someone's present thoughts, feelings, or intentions.

Do not use this project for impersonation, deception, harassment, or stalking.

## Acknowledgements & Licence

Thanks to [前任.skill](https://github.com/therealXiaomanChu/ex-skill) for its exploration of persona style distillation, and to [TraceMemo（迹忆）](https://github.com/Wxw-Gu/TraceMemo) for providing the ability to export historical WeChat conversations.

Third-party projects remain subject to their respective licences.

[V1.1.0 · Python 3.10+](pyproject.toml) · [MIT License](LICENSE) · [LeonYIN-git](https://github.com/LeonYIN-git)

---

## A Final Note

Over eight months, 37,000 messages, and countless beautiful memories.

Perhaps these are the traces that the time we once shared has left behind in the digital world.

Human memory is a peculiar thing. I can barely remember the mathematical formulas I learnt in class, yet I still remember the breeze of that summer, the conversations that seemed insignificant at the time, and countless moments that once felt entirely ordinary.

Back then, I thought there would always be more time. Only later did I realise that those ordinary moments were perhaps the most precious parts of the story.

PersonaDistill began with a deeply personal thought.

If I were to entrust those old conversations to AI, how many details of the past could it reconstruct?

From linguistic patterns to personal beliefs, from shared memories to cognitive modelling, an idea born out of emotion gradually evolved, through countless iterations, into an exercise in engineering and reason.

Of course, 37,000 messages may constitute a substantial dataset, but they can never define an entire person.

An algorithm can retrieve the words that were once spoken, but it can never answer the questions that were left unanswered.

Technology can preserve memories, but it cannot turn back time.

Perhaps the meaning of this project lies not in bringing someone back, but in exploring how humanity's most intricate, delicate, and easily faded memories might be preserved through technology.

There will be other summers. The wind will continue to wander through familiar streets.

But the summer that once belonged to us now has a timestamp of its own.

**Distill the patterns. Preserve the memories.**
