# Clear and Effective Communication
## A reference guide to language standards, information design, learning methods, and communication protocols

**Purpose:** Select and combine methods that help people find, understand, remember, and act on information accurately.

**Scope:** This guide covers the 22 methods in the original comparison, plus Teach-Back as a distinct related technique. It is a practical synthesis, not a new formal standard. Examples are original illustrations, not certified implementations of any standard. Sources are linked within each section.

## Contents

- [1. Language standards and writing systems](#1-language-standards-and-writing-systems)
- [2. Information structure](#2-information-structure)
- [3. Learning and cognitive load](#3-learning-and-cognitive-load)
- [4. Preventing misunderstanding](#4-preventing-misunderstanding)
- [5. Method selection](#5-method-selection)
- [6. Combining methods](#6-combining-methods)
- [7. Unified communication framework](#7-unified-communication-framework)
- [8. Practical templates](#8-practical-templates)
- [9. Quality and verification](#9-quality-and-verification)
- [10. MAPSL platform communication assessment](#10-mapsl-platform-communication-assessment)

## Introduction

Clear communication is successful when the recipient can form an accurate understanding and use it for the intended purpose. Shorter text can help, but brevity alone is not the goal. A short instruction that omits a necessary condition is worse than a longer instruction that prevents a mistake.

Communication has several layers:

| Layer | Question it answers |
|---|---|
| Language | Are the words and sentences unambiguous? |
| Structure | Can the reader find the relevant information? |
| Learning | Does the reader have the knowledge needed to understand it? |
| Action | Does the reader know what to do and when? |
| Verification | Can we establish that the message was understood or acted on correctly? |

The methods below address different layers. They are not interchangeable. Some are formal standards; some are commercial methodologies; some are research-based theories or instructional techniques; others are practical conventions.

---

## 1. Language standards and writing systems

### 1.1 ASD-STE100 — Simplified Technical English (STE)

**Type:** International standard; controlled natural language.

**What it is:** A defined subset of English originally developed for aerospace maintenance documentation. It controls general vocabulary, word meanings, grammatical forms, and writing patterns to make technical text less ambiguous, particularly for readers whose first language is not English.

**How it works:** The standard has writing rules and a dictionary. Approved general words have specified meanings and grammatical uses. Technical names and technical verbs can be used under defined conditions. The writer limits sentence complexity, uses direct procedural commands, and avoids ambiguous references and inconsistent synonyms.

**How to apply it:** Identify the component or actor; select the precise term; state the action; separate steps; place conditions and warnings where needed. Use the same term for the same component throughout. Consult the actual dictionary and rules when formal compliance matters.

**Example:**

- Unclear: “Following the disconnection of the unit, proceed with removal of the securing hardware.”
- STE-inspired: “Disconnect the unit. Remove the screws that attach the unit to the frame.”

**Best use:** Maintenance manuals, installation instructions, troubleshooting procedures, technical service information, and translation-sensitive procedural documents.

**Limitations:** Strict STE can be too restrictive for storytelling, nuanced arguments, and general conversation. It does not by itself establish that instructions are complete, safe, or correct. Short sentences alone do not establish compliance.

**Combine with:** Information Mapping for document structure; NASA-style requirements for measurable outcomes; Plain Language for reader testing.

**Source:** [Official ASD-STE100 website and FAQ](https://www.asd-ste100.org/STE_faq.html).

### 1.2 ISO 24495-1 — Plain Language

**Type:** International standard for plain-language documents.

**What it is:** A reader-centered approach to communication. The standard focuses on whether the intended audience receives information that is relevant, findable, understandable, and usable, rather than requiring a fixed vocabulary.

**How it works:** Begin with the reader's purpose and knowledge. Select the material that supports that purpose. Organize it so readers can locate it, interpret it, and complete their task. Evaluate the result with representative readers where possible.

**How to apply it:** Identify the audience and desired action. Use familiar terms, descriptive headings, logical sequence, and accessible presentation. Explain specialized terms when needed. Test whether readers can find answers and act correctly, rather than relying only on a readability score.

**Example:**

- Unclear: “Applicants are required to furnish supplementary documentation prior to the expiration of the submission window.”
- Plain language: “Send the additional documents by Friday at 5 p.m.” (Specify the date and time zone if relevant.)

**Best use:** Public information, workplace policies, websites, email, forms, administrative notices, and explanations for mixed audiences.

**Limitations:** Plain language permits different wording for different audiences. It is not a formal machine-readable grammar, and simple words do not guarantee accessibility or legal accuracy. Technical distinctions must remain intact.

**Combine with:** BLUF, Easy-to-Read, CDC Clear Communication Index, and usability testing.

**Source:** [ISO 24495-1:2023](https://www.iso.org/standard/78907.html).

### 1.3 Caterpillar Technical English (CTE)

**Type:** Historical industrial controlled language.

**What it is:** A controlled technical writing approach associated with Caterpillar's documentation and machine-translation efforts. Unlike Caterpillar's earlier Fundamental English initiative, CTE emphasized consistent technical language suitable for translation, rather than simply minimizing the vocabulary.

**How it works:** Restrict ambiguous word usage and grammar. Standardize component names and technical meanings. Apply authoring checks to improve consistency before translation.

**How to apply it:** Maintain a terminology database. Define each approved component name and prohibited synonym. Write sentences that make actors, objects, and relationships explicit. Review documents for terminology drift and translation ambiguities.

**Example:** A manual uses “retaining pin” every time it refers to the same part, instead of alternating among “pin,” “fastener,” and “locking piece.”

**Best use:** Industrial service manuals, large multilingual documentation collections, terminology management, and localization workflows.

**Limitations:** This is primarily a historical industry example, not a recommendation to adopt a currently available public Caterpillar certification standard. Detailed proprietary rules may not be accessible. The example illustrates the general approach, not an authenticated CTE rule.

**Combine with:** ASD-STE100, Global English, translation glossaries, and controlled-authoring software.

**Source:** [ScienceDirect overview of controlled languages](https://www.sciencedirect.com/topics/social-sciences/controlled-languages); [historical overview of Caterpillar controlled English](https://www.urhoba.net/en/series/controlled-languages-and-clear-communication).

### 1.4 Basic English

**Type:** Historical restricted-vocabulary language system.

**What it is:** C. K. Ogden's approach to a reduced form of English, built around a core vocabulary of 850 words with provisions for additional specialized vocabulary. Its objective was to reduce the vocabulary burden of learning and using English.

**How it works:** Express less familiar ideas using combinations of common words and basic grammatical patterns. The approach emphasizes a small reusable vocabulary rather than the shortest possible wording.

**How to apply it:** Identify difficult words. Replace them with familiar equivalents or explain them in terms the audience already knows. Preserve specialized terms that the reader must eventually learn.

**Example:** Explain “evaporate” as “change from a liquid into a gas,” then introduce the scientific term. This is a restricted-vocabulary-inspired example, not a verified Basic English sentence.

**Best use:** Introductory English teaching, beginner glossaries, and initial explanations for learners with limited vocabulary.

**Limitations:** A strict vocabulary limit can make explanations longer or less precise. It is not an ideal default for advanced technical content, and learning a specialized term may be easier than repeatedly describing it indirectly.

**Combine with:** Pre-training, Plain Language, and progressive introduction of technical vocabulary.

**Source:** [Controlled languages overview](https://www.sciencedirect.com/topics/social-sciences/controlled-languages).

### 1.5 Attempto Controlled English (ACE)

**Type:** Formal controlled natural language; knowledge representation.

**What it is:** A subset of English developed through the University of Zurich's Attempto project. It is designed so supported sentences can be parsed into a formal representation for logical interpretation.

**How it works:** A defined grammar and interpretation rules restrict how statements can be expressed. A parser transforms valid statements into structured representations. Compatible reasoning systems can then evaluate implications, consistency, or queries within their supported logical scope.

**How to apply it:** Define domain entities and relationships. Express rules and facts in supported grammatical constructions. Parse the statements and inspect the formal interpretation before relying on them.

**Example:**

```text
Every administrator is a user.
John is an administrator.
```

A reasoning system operating on the intended representation can derive that John is a user. Real implementations require a compatible parser, vocabulary, and reasoning configuration.

**Best use:** Business rules, ontologies, knowledge bases, formal specifications, and machine-interpretable domain models.

**Limitations:** It requires tooling and familiarity with supported grammar. Human-readable does not mean intuitive for every reader. Logical consistency does not establish real-world truth or adequate domain modeling.

**Combine with:** NASA-style requirements, a terminology glossary, and automated validation.

**Source:** [University of Zurich Attempto Project](https://attempto.ifi.uzh.ch/site/main.php?text=description%2Fdescription.html).

### 1.6 Global English

**Type:** International-audience writing practice; not one universal standard.

**What it is:** A set of writing practices for readers across linguistic and cultural backgrounds. One documented approach is John R. Kohl's *The Global English Style Guide*.

**How it works:** Reduce avoidable ambiguity, idiomatic expressions, culturally dependent references, and grammatical complexity. Favor explicit relationships, consistent terms, and formats that are easy to localize.

**How to apply it:** Avoid idioms and unexplained abbreviations. Specify dates, time zones, currencies, and units clearly. Make the subject and object explicit. Use consistent terminology and account for translation needs.

**Example:**

- Idiomatic: “Let's touch base and get the ball rolling before close of business.”
- Global English: “Meet at 2 p.m. Eastern Time to start the project.” (Add the date when needed.)

**Best use:** International teams, translated software interfaces, customer support, cross-border business communication, and global documentation.

**Limitations:** There is no single fixed Global English vocabulary. Local expectations and accessibility needs still differ. Removing idioms does not resolve cultural assumptions or incorrect translations.

**Combine with:** Plain Language, controlled terminology, and localization review.

**Source:** [Kohl, The Global English Style Guide](https://www.oreilly.com/library/view/the-global-english/9781599946573/); [SAS Global English guidelines](https://communities.sas.com/t5/Getting-Started/Global-English-Guidelines-for-Community-Members/ta-p/223719).

### 1.7 CDC Clear Communication Index

**Type:** Research-informed assessment tool.

**What it is:** A tool created by the US Centers for Disease Control and Prevention to develop and evaluate public communication materials, particularly public health information.

**How it works:** The evaluator identifies the audience, purpose, and primary message. The Index assesses aspects of the message, language, presentation, recommendations, numerical information, risk, and relevant scientific uncertainty. Applicable criteria depend on the type of material.

**How to apply it:** Define the audience before writing. Make the primary message and requested behavior apparent. Explain numbers using appropriate context and denominators. Review risks and uncertainty explicitly. Score the material using the official tool, then revise weak areas and test with readers.

**Example:** Instead of saying “Risk increased by 100%,” explain that the estimated frequency increased from 1 in 1,000 to 2 in 1,000 over a specified period, if those are the underlying data.

**Best use:** Public notices, health communication, consumer instructions, risk explanations, and quality assurance for audience-facing materials.

**Limitations:** It is an evaluation framework, not a grammar standard. A good score does not prove factual correctness or that every reader will understand the material. Adaptations outside public health should be identified as such.

**Combine with:** ISO Plain Language, BLUF, and representative audience testing.

**Source:** [CDC Clear Communication Index](https://www.cdc.gov/ccindex/).

---

## 2. Information structure

### 2.1 BLUF — Bottom Line Up Front

**Type:** Communication convention used in military and professional writing.

**What it is:** Present the most important conclusion, decision, request, or finding at the start. Background and supporting detail follow.

**How it works:** Readers can identify the purpose quickly, even when time is limited. They can choose whether to read the supporting material without first searching for the conclusion.

**How to apply it:** Begin with the decision or required action. Include an owner or deadline when relevant. Follow with reasons, evidence, uncertainty, and further context. If the conclusion is provisional, say so immediately.

**Example:** “Replace the printer. The estimated repair cost exceeds the price of a suitable replacement. Confirm the supplier's quote before ordering.”

**Best use:** Emails, executive summaries, status reports, alerts, decision briefs, and AI-agent completion reports.

**Limitations:** Some exploratory conversations, sensitive discussions, and narratives need a different sequence. A premature conclusion can bias the reader. Do not conceal qualifications that materially change the main point.

**Combine with:** Pyramid Principle for supporting reasoning; SBAR for escalation; Grice's Maxims for relevance.

**Source:** [US Army Armor Writer's Guide](https://www.lineofdeparture.army.mil/Journals/Armor/Armor-Writers-Guide/).

### 2.2 The Minto Pyramid Principle

**Type:** Structured reasoning and business communication methodology.

**What it is:** Barbara Minto's approach to organizing ideas around a central message, with supporting claims grouped beneath it and evidence beneath those claims.

**How it works:** Each level answers the question raised by the level above. Related reasons form coherent groups, ordered logically. The writer works out the reasoning before presenting it, rather than simply moving a conclusion to the top of an otherwise disorganized report.

**How to apply it:** State the central recommendation. Identify the reasons that jointly support it. Check for overlapping or missing reasons. Attach the appropriate evidence to each reason. Revise the central claim when the evidence does not support it.

**Example:**

```text
Keep the existing system for another year.
├── Replacement costs exceed the available budget.
├── The current system meets essential performance requirements.
└── The proposed migration introduces operational risks.
```

Each branch would contain evidence, assumptions, and relevant counterarguments.

**Best use:** Business proposals, analytical reports, strategic recommendations, research summaries, and decision documents.

**Limitations:** A well-organized argument can still be wrong. Do not force complex evidence into artificially exclusive categories or omit important contradictions for structural neatness.

**Combine with:** BLUF, explicit evidence classification, and independent review.

**Source:** [Barbara Minto, Pyramid Principle concept](https://www.barbaraminto.com/concept).

### 2.3 Information Mapping

**Type:** Formal commercial structured-writing methodology.

**What it is:** A method for analyzing and presenting information in reusable, clearly identified units. It treats document structure as a component of comprehension rather than decoration.

**How it works:** Information is classified by its function. Common types include facts, concepts, structures, processes, procedures, and principles. Each calls for a presentation appropriate to what the reader must learn or do.

**How to apply it:** Identify the purpose of each section. Separate definitions from actions, policies from examples, and system descriptions from procedures. Give each unit a meaningful heading. Use tables for comparisons, steps for procedures, and diagrams for relationships when they improve understanding.

**Example:** Instead of a long paragraph about requesting leave, separate the content into eligibility, required information, submission procedure, approval rules, and exceptions.

**Best use:** Standard operating procedures, policy manuals, knowledge bases, technical support, and large documentation systems.

**Limitations:** Excessive fragmentation can destroy context and make relationships harder to follow. The formal branded method is more specific than generic use of headings or lists.

**Combine with:** Diátaxis for choosing document purpose; STE for procedures; Plain Language for presentation.

**Source:** [Information Mapping — method overview](https://informationmapping.com/pages/what-is-the-information-mapping-method).

### 2.4 Diátaxis

**Type:** Documentation architecture framework.

**What it is:** An approach that distinguishes four documentation types by the reader's immediate needs: learning through practice, performing a task, consulting facts, or developing conceptual understanding.

| Type | Reader's need | Content pattern | Example |
|---|---|---|---|
| Tutorial | Learn a new skill | Guided practice with a dependable result | Build your first project |
| How-to guide | Complete a task | Goal-oriented steps | Reset a forgotten password |
| Reference | Look up accurate facts | Consistent descriptions and specifications | List of commands and arguments |
| Explanation | Understand a subject | Relationships, reasons, context, trade-offs | Why authentication works this way |

**How it works:** The same subject can appear in multiple document types because readers need different forms of information at different times. A tutorial is optimized for learning, not completeness; a reference is optimized for accurate lookup, not teaching.

**How to apply it:** Identify the reader's current activity. Choose the documentation type that serves it. Write for that purpose and link to complementary content instead of attempting to serve all four purposes in every page.

**Best use:** Software documentation, game guides, product help centers, technical wikis, and knowledge libraries.

**Limitations:** It is not a mandatory folder hierarchy or sequential curriculum. Readers can move among the four types. It does not prescribe a sentence-level style or guarantee content accuracy.

**Combine with:** Information Mapping, Progressive Disclosure, and Worked Examples.

**Source:** [Diátaxis — official introduction](https://diataxis.fr/start-here/).

---

## 3. Learning and cognitive load

### 3.1 Cognitive Load Theory (CLT)

**Type:** Research-based instructional theory.

**What it is:** A theory of learning associated with John Sweller and colleagues. It examines how the limited capacity of working memory interacts with prior knowledge and the design of instructional tasks.

**How it works:** New learners must actively process unfamiliar elements and their relationships. Experienced learners can use knowledge organized in long-term memory to handle those elements more efficiently. Instruction should manage the difficulty of the material and minimize mental effort caused by confusing presentation.

**How to apply it:** Identify prerequisite knowledge. Break complex tasks into meaningful units. Avoid making learners switch repeatedly between related explanations and illustrations. Provide guidance and examples initially, then reduce assistance as competence increases.

**Example:** Teach a new spreadsheet user how cell references work before introducing a formula that combines references, conditional logic, and lookup functions.

**Best use:** Beginner training, technical onboarding, complex instruction, curriculum design, and interface design informed by learning research.

**Limitations:** Reducing every challenge is not desirable. Learning requires useful mental effort and practice. What overwhelms a novice may be redundant for an expert. The theory has evolved, and simplified accounts of load categories should not be treated as precise measurements.

**Combine with:** Worked Examples, Mayer's Multimedia Learning Principles, and Progressive Disclosure.

**Source:** [Sweller and colleagues, cognitive load theory and managing working memory load](https://doi.org/10.1177/0963721420922183).

### 3.2 Mayer's Multimedia Learning Principles

**Type:** Research-based instructional design principles.

**What it is:** Richard Mayer's principles for designing learning materials that combine verbal and visual information. The theory recognizes limited processing capacity and the learner's active role in integrating information with prior knowledge.

| Principle | Practical application |
|---|---|
| Multimedia | Use relevant graphics with words when they clarify the material. |
| Coherence | Remove decorative or irrelevant information. |
| Signaling | Draw attention to essential relationships or steps. |
| Segmenting | Let learners process complex material in manageable sections. |
| Pre-training | Introduce the names and functions of important components first. |
| Spatial contiguity | Put labels and explanations near what they describe. |
| Temporal contiguity | Present corresponding narration and animation at useful moments. |
| Redundancy | Avoid unnecessary competing presentations of the same material. |
| Modality | Choose spoken or written words according to the task and media demands. |
| Personalization | Use appropriately direct, human-centered language. |

**How to apply it:** Identify what the learner must understand. Choose a visual only if it helps. Label relevant components, remove distracting elements, and control the pace of complex demonstrations. Provide accessible alternatives such as captions and transcripts.

**Example:** To explain a mechanical pump, label its inlet and outlet directly on a simple diagram. Introduce both parts before showing how fluid moves through the pump.

**Best use:** Educational videos, diagrams, visual guides, e-learning, and technical demonstrations.

**Limitations:** The principles are conditional on task, audience, and medium. Avoid interpreting redundancy as a reason to remove required captions, transcripts, or other accessibility features. Decorative imagery may be appropriate for purposes other than instruction.

**Combine with:** Cognitive Load Theory, Worked Examples, and Easy-to-Read.

**Sources:** [Mayer, Using multimedia for e-learning](https://doi.org/10.1111/JCAL.12197); [Mayer and Pilegard, segmenting and pre-training](https://doi.org/10.1017/9781108894333.025).

### 3.3 Progressive Disclosure

**Type:** Information and interface design pattern.

**What it is:** Present the most commonly needed information or controls first. Make additional complexity available when the user needs it.

**How it works:** The initial presentation has a manageable number of choices. Secondary material remains accessible through clear navigation, expandable sections, links, or advanced settings. This reduces clutter without permanently removing functionality.

**How to apply it:** Identify the common task and information needed to complete it. Show those items by default. Place specialized controls or details in discoverable secondary locations. Keep safety-critical information and consequential options visible when relevant.

**Example:** A search interface displays a search field and a Filter button. Advanced filter options appear in a dedicated dialog instead of filling the main screen.

**Best use:** Websites, software interfaces, dashboards, help systems, and learning materials that offer different levels of detail.

**Limitations:** Hidden information may become difficult to discover. More interaction steps may frustrate expert users. Do not hide important costs, permissions, warnings, or decisions behind optional detail.

**Combine with:** Diátaxis, Plain Language, and Cognitive Load Theory.

**Source:** [Nielsen Norman Group — Progressive Disclosure](https://www.nngroup.com/articles/progressive-disclosure/).

### 3.4 Carroll's Minimalist Instruction

**Type:** Instructional design methodology.

**What it is:** John Carroll's approach to teaching practical skills through meaningful activity, particularly in computer and tool training. It recognizes that learners often arrive with relevant experience and want to accomplish real tasks.

**How it works:** Give learners an achievable task early. Supply the instructions needed to perform it, allow appropriate exploration, and help learners recognize and recover from mistakes. Remove introductory material that does not help the task.

**How to apply it:** Choose a useful, safe task. Provide the minimum necessary orientation. Offer short instructions and clear success criteria. Include common failure symptoms and recovery actions. Allow learners to explore beyond the example once they are ready.

**Example:** Rather than requiring a learner to read a complete photo editor manual, guide them through cropping and saving a copy of an image. Explain how to undo a mistaken crop.

**Best use:** Software onboarding, workplace tool training, interactive tutorials, and practical skills.

**Limitations:** Minimal instruction is not the same as unguided discovery. Hazardous tasks and unfamiliar complex operations may require substantial prerequisite knowledge or supervision. Essential recovery and safety information must remain.

**Combine with:** Diátaxis tutorials, Worked Examples, and Progressive Disclosure.

**Source:** [Creating Minimalist Instruction — International Journal of Designs for Learning](https://scholarworks.iu.edu/journals/index.php/ijdl/article/view/12887).

### 3.5 Worked Example Method

**Type:** Research-based instructional technique.

**What it is:** Teach a task by demonstrating a completed example with the reasoning and steps needed to produce the result. Learners study how the solution works before attempting a similar task independently.

**How it works:** The example reduces the need for a novice to search for a solution without knowing the relevant method. As competence grows, remove some of the provided steps and eventually ask learners to solve new problems without guidance.

**How to apply it:** Select a representative problem. Show the starting state, each meaningful step, the reason for the step, and the completed result. Provide a partially completed practice problem and then a new independent problem. Check transfer to different situations.

**Example:** Show how to calculate a percentage discount: a $50 item with a 20% discount saves $10, leaving a $40 price. Then give a new item and discount for the learner to calculate.

**Best use:** Mathematics, programming, troubleshooting, technical procedures, strategy instruction, and skills with identifiable solution steps.

**Limitations:** Learners may imitate surface steps without understanding the underlying rule. Worked examples can become redundant for experienced learners. A single example may not represent all valid cases.

**Combine with:** Cognitive Load Theory, self-explanation, and guidance fading.

**Source:** [Cognitive-load theory: worked examples and guidance fading](https://doi.org/10.1177/0963721420922183).

### 3.6 Easy-to-Read (E2R)

**Type:** Accessibility-oriented communication guidelines.

**What it is:** A method for making information accessible, especially to people with intellectual disabilities and others who benefit from adapted communication. Inclusion Europe's guidelines provide one established approach.

**How it works:** Use familiar language, clear sentence patterns, accessible typography, logical organization, and helpful pictures where appropriate. Involve people from the intended audience in checking the material.

**How to apply it:** Explain unfamiliar terms. Divide information into small units. Use clear headings and readable presentation. Avoid unnecessary metaphors and abbreviations. Ask representative readers to identify the main message and describe what they would do next.

**Example:** Instead of “Attendance is contingent upon prior registration,” write “You must register before you can attend the event.” Add how and when to register.

**Best use:** Accessible public services, health information, rights and responsibilities, and instructions for audiences with specific comprehension needs.

**Limitations:** Easy-to-Read is more than reducing reading grade level. Do not infantilize adult readers or assume the same accommodations work for everyone. Adapted content must preserve rights, options, and important qualifications.

**Combine with:** Plain Language, visual accessibility, and Teach-Back.

**Source:** [Inclusion Europe — Easy-to-Read guidelines](https://inclusion.eu/easy-to-read/guidelines/).

### 3.7 Feynman Technique

**Type:** Informal learning and self-explanation technique, commonly named after Richard Feynman.

**What it is:** Attempt to explain a subject in simple, accurate terms to expose gaps in your understanding. The act of constructing an explanation forces you to connect ideas rather than rely on memorized labels.

**How it works:** Choose a concept, explain it without unnecessary jargon, identify where your explanation fails, consult reliable material, and revise. Examples and analogies help when their limitations are clear.

**How to apply it:** Explain the concept without copying the source. Identify vague statements, circular definitions, and unexplained causal links. Research those gaps. Rewrite the explanation and test it against counterexamples or practice problems.

**Example:** Explaining a database index as a way to locate records without examining every record is a useful start. Then explain why maintaining indexes consumes resources and why not every query benefits from one.

**Best use:** Self-study, preparing lessons, explaining difficult concepts, and diagnosing gaps in one's own knowledge.

**Limitations:** Fluent explanations can still contain errors. The popular technique is not a formal standard or proof of mastery. It does not replace independent sources, retrieval practice, or problem solving.

**Combine with:** Teach-Back, Worked Examples, and source verification.

**Source:** [Ohio State University Dennis Learning Center — The Feynman Technique](https://dennislearningcenter.osu.edu/the-feynman-technique/).

---
## 4. Preventing misunderstanding

### 4.1 Grice's Maxims of Communication

**Type:** Philosophical and linguistic framework for cooperative conversation.

**What it is:** H. P. Grice's account of how people cooperate to convey meaning in conversation. The four categories describe expectations that help listeners interpret what a speaker says and implies.

| Maxim | Practical communication principle |
|---|---|
| Quantity | Provide the information needed for the current purpose, without unnecessary detail. |
| Quality | Avoid claims you believe are false or lack adequate support. |
| Relation | Keep contributions relevant to the shared purpose. |
| Manner | Avoid obscurity and ambiguity; organize the message clearly. |

**How it works:** Listeners interpret statements in light of the shared context and expected cooperation. These expectations also help explain implied meaning, including indirect requests and irony. For technical communication, explicitly stating important facts is often preferable to requiring the recipient to infer them.

**How to apply it:** Check each statement for relevance, sufficiency, evidence, and clarity. Identify what the recipient might reasonably infer. Correct misleading implications and distinguish confirmed information from assumptions.

**Example:** If asked whether a software release is ready, avoid simply answering “The tests passed” when the security review is pending. Say “The tests passed. The required security review is still pending, so the release is not ready.”

**Best use:** Everyday communication, AI response guidelines, collaborative problem solving, status reporting, and editorial review.

**Limitations:** Grice's maxims are part of a theory of conversational meaning, not a formal writing standard. Human communication can legitimately involve humor, implication, tact, or indirect language. Different cultures and contexts may have different expectations.

**Combine with:** BLUF, Plain Language, and explicit uncertainty reporting.

**Source:** [Stanford Encyclopedia of Philosophy — Paul Grice](https://plato.stanford.edu/entries/grice/).

### 4.2 SBAR — Situation, Background, Assessment, Recommendation

**Type:** Structured handoff and escalation protocol, widely used in healthcare.

**What it is:** A consistent format for communicating a problem, relevant history, current assessment, and recommended next action. It helps recipients identify what requires attention and what decision is needed.

| Component | Question to answer | Example |
|---|---|---|
| Situation | What is happening now? | The scheduled report did not publish. |
| Background | What prior information matters? | The scheduler ran, but no output file appeared. |
| Assessment | What does the evidence suggest? | The publication step may have failed; the cause is unconfirmed. |
| Recommendation | What should happen next? | Inspect the publication log before retrying. |

**How to apply it:** Describe the immediate problem first. Include only the history needed to understand it. Separate observed evidence from interpretation. End with a clear request or recommended action, including urgency and ownership where needed.

**Best use:** Incident escalation, shift handoffs, operational support, time-sensitive decisions, and concise requests for assistance.

**Limitations:** The format cannot replace a complete incident investigation. Recommendations may be tentative or outside the sender's authority. Do not delay an urgent alert to fill every section.

**Combine with:** BLUF, Closed-Loop Communication, and evidence-based assessments.

**Source:** [AHRQ TeamSTEPPS — communication tools](https://www.ahrq.gov/teamstepps-program/curriculum/communication/overview/index.html).

### 4.3 Closed-Loop Communication

**Type:** Communication verification protocol.

**What it is:** A method for confirming that a specific message has reached the intended recipient and has been interpreted correctly. In a check-back, the receiver repeats the message and the sender confirms or corrects it.

**How it works:**

1. The sender gives an instruction or message to an identified recipient.
2. The recipient repeats the essential information or their understanding.
3. The sender confirms the interpretation or corrects it.
4. When the task requires it, the recipient reports completion and the responsible owner checks the evidence. This fourth step is an operational extension, not an inherent requirement of every check-back.

**Example:**

> Sender: “Restart the test server only. Leave the production server running.”
>
> Receiver: “Restart the test server; do not restart production.”
>
> Sender: “Correct.”

**Best use:** Safety-sensitive work, operational handoffs, task delegation, emergency response, and consequential human–AI coordination.

**Limitations:** Repeating a message does not establish that it was carried out. A receiver may repeat words without understanding the underlying concept. Requiring a check-back for every low-risk message creates unnecessary friction.

**Combine with:** SBAR, measurable acceptance criteria, and Teach-Back when conceptual understanding matters.

**Source:** [AHRQ TeamSTEPPS — check-back and closed-loop communication](https://www.ahrq.gov/teamstepps-program/curriculum/communication/overview/index.html).

### 4.4 Teach-Back

**Type:** Understanding-verification technique, established in health communication.

**What it is:** Ask the recipient to explain the information or intended action in their own words. The purpose is to check whether the explanation was effective, not to grade or embarrass the recipient.

**How it works:** After presenting a manageable amount of information, ask the learner to describe how they would use it. Listen for omissions and misunderstandings. Explain the problematic part differently, then check understanding again.

**How to apply it:** Use a specific, nonjudgmental prompt, such as “To check whether I explained this clearly, how would you decide which file to restore?” Avoid yes-or-no questions such as “Do you understand?”

**Example:** After explaining a backup procedure, ask the trainee to describe which backup they would select, how they would protect the original files, and how they would verify the restored copy.

**Best use:** Training, patient education, onboarding, complex instructions, and situations in which interpreting the message correctly matters more than merely receiving it.

**Limitations:** A correct explanation does not guarantee successful execution or long-term retention. For practical skills, follow it with a demonstration or independent task. Use it proportionately rather than as a routine interrogation.

**Combine with:** Feynman Technique, Closed-Loop Communication, and Worked Examples.

**Source:** [AHRQ TeamSTEPPS — teach-back](https://www.ahrq.gov/teamstepps-program/curriculum/communication/overview/index.html).

### 4.5 NASA-Style Requirements Writing

**Type:** Systems engineering guidance for specifying and verifying requirements.

**What it is:** NASA's systems engineering guidance describes characteristics of well-formed requirements. A requirement identifies an obligated system or entity, the required outcome or constraint, and any conditions necessary to evaluate it.

**How it works:** Requirements use consistent obligation language, state one coherent requirement at a time, and avoid subjective or ambiguous wording. Each requirement must be feasible, traceable to a need, and verifiable. When possible, specify the outcome rather than unnecessarily dictating implementation.

**How to apply it:** Identify the responsible system and required behavior. State the operating conditions. Use measurable thresholds where meaningful. Define the verification method and keep rationale separate. Review the complete requirement set for conflicts, gaps, and feasibility.

**Example:**

- Vague: “The application should load quickly.”
- Testable: “The application shall display the home page within two seconds of launch in at least 95 of 100 cold-start trials on the specified reference hardware and test dataset.”

The reference hardware, network conditions, dataset, and definition of a displayed page must be defined before testing. The numbers are illustrative, not recommended performance targets.

**Best use:** Engineering specifications, software acceptance criteria, contracts, project scope, test planning, and bounded AI-agent assignments.

**Limitations:** A measurable requirement can still be irrelevant, infeasible, or incorrect. Do not invent thresholds merely to make wording look precise. Obtain approval for consequential targets and distinguish requirements from recommendations.

**Combine with:** STE for procedural clarity, ACE for formal modeling where appropriate, and traceability and verification practices.

**Source:** [NASA Systems Engineering Handbook — Appendix C: How to Write a Good Requirement](https://www.nasa.gov/reference/system-engineering-handbook-appendix/).

---

## 5. Method selection

Choose a method based on the problem, not its popularity. The following table summarizes the distinctive contribution of each approach.

| Method | Primary communication problem | Best application |
|---|---|---|
| ASD-STE100 | Ambiguous technical language | Technical procedures |
| ISO Plain Language | Information is difficult to find, understand, or use | General audience documents |
| Caterpillar Technical English | Inconsistent technical terminology and translation | Industrial documentation |
| Basic English | Limited learner vocabulary | Introductory language learning |
| Attempto Controlled English | Ambiguity in logical interpretation | Machine-interpretable rules |
| Global English | Cross-language ambiguity and idioms | International documentation |
| CDC Clear Communication Index | Ineffective audience-facing communication | Public and risk information review |
| BLUF | The main point is buried | Decisions and status reports |
| Minto Pyramid Principle | Reasons and evidence are poorly organized | Analytical and business writing |
| Information Mapping | Information is difficult to locate or reuse | Manuals and knowledge bases |
| Diátaxis | Documentation does not match the reader's purpose | Help centers and technical wikis |
| Cognitive Load Theory | Instruction overwhelms working memory | Training and instructional design |
| Mayer's Principles | Words and visuals compete or confuse | Multimedia learning |
| Progressive Disclosure | Too much complexity appears at once | Interfaces and layered documentation |
| Minimalist Instruction | Reading delays meaningful practice | Practical onboarding |
| Worked Examples | Novices lack a usable solution method | Procedural and analytical learning |
| Easy-to-Read | Communication is inaccessible to the target audience | Adapted accessible information |
| Feynman Technique | The explainer has gaps in understanding | Self-study and explanation preparation |
| Grice's Maxims | Communication is irrelevant, misleading, or unclear | General cooperative communication |
| SBAR | Problems and handoffs lack structure | Escalation and incident communication |
| Closed-Loop Communication | Correct receipt and interpretation are uncertain | Consequential instructions |
| Teach-Back | Conceptual understanding is uncertain | Education and instruction verification |
| NASA Requirements Writing | Outcomes are ambiguous or untestable | Specifications and acceptance criteria |

### Practical selection questions

1. Does the recipient primarily need to understand, decide, act, or look up a fact?
2. What does the recipient already know?
3. Is ambiguity in wording, information structure, prior knowledge, or task ownership the main problem?
4. What is the cost of misunderstanding?
5. Is a formal standard, a verified result, or simply a clear explanation required?

For a low-risk factual question, a direct plain-language answer may be sufficient. For a consequential technical task, precise requirements, a clear procedure, and verification may all be necessary.

## 6. Combining methods

### 6.1 General professional communication

Use Plain Language to make the message accessible, BLUF to prioritize the main point, and Grice's Maxims to control relevance and evidential quality. Use the Pyramid Principle if the decision needs substantial supporting reasoning.

**Example structure:** Decision → reason → evidence → uncertainty → required action.

### 6.2 Technical manuals and knowledge bases

Use Diátaxis to determine the purpose of a page. Use Information Mapping to organize its contents. Use STE-inspired writing or the actual ASD-STE100 standard where required for procedural language. Apply Global English for international readers and maintain a terminology glossary.

**Example structure:** Purpose → prerequisites → procedure → expected result → troubleshooting → related reference.

### 6.3 Teaching unfamiliar subjects

Begin with a useful learning objective. Use pre-training to introduce necessary terms, Cognitive Load Theory to manage complexity, Worked Examples to demonstrate the skill, and Carroll's Minimalist Instruction to enable meaningful early practice. Apply Progressive Disclosure so advanced details remain available without overwhelming the learner. Use Teach-Back and independent practice to check comprehension.

**Example: Teaching a new player a multiplayer strategy game.**

- Define the objective of the game and essential terms such as lane, objective, resource, and retreat.
- Demonstrate one common situation and explain the decision.
- Let the player practice the decision.
- Introduce exceptions and advanced concepts only once the basics are understood.
- Maintain a separate reference page for statistics and a separate explanation page for strategic trade-offs.

This example describes a possible learning sequence; Diátaxis itself does not prescribe a fixed curriculum.

### 6.4 AI-agent instructions and technical project coordination

Use NASA-style requirements to define a verifiable outcome. Use STE-inspired wording for discrete actions and scope boundaries. Use Information Mapping to separate constraints, context, deliverables, and evidence. Apply Grice's Maxims to avoid unsupported claims. Use BLUF for reporting and SBAR for escalation. Use proportionate closed-loop confirmation when uncertainty has consequential effects.

A clear assignment does not grant additional authority. The recipient must still follow applicable permissions, project instructions, and approval requirements. Likewise, acknowledgement of an instruction does not prove successful execution. Verify the actual result.

### 6.5 Public and accessible communication

Use Plain Language as the foundation. Apply the CDC Clear Communication Index when appropriate to evaluate the message, requested action, and numerical information. Adapt the material using Easy-to-Read guidelines when the audience requires it. Involve representative readers and test real understanding rather than assuming that a readability score is sufficient.

## 7. Unified communication framework

The following is a proposed synthesis of the methods in this guide. It is not an official standard and has not been independently validated as a unified framework.

### 7.1 Establish purpose and audience

- Identify the desired outcome: understanding, decision, action, or factual lookup.
- Identify the audience's prior knowledge, language, accessibility needs, and available time.
- Establish what information is necessary and what is outside scope.

### 7.2 Present the important information first

- State the main conclusion, purpose, or learning objective early.
- Make consequential conditions and uncertainty visible alongside the main point.
- Follow with the information necessary to support that point.

### 7.3 Establish a shared vocabulary

- Define unfamiliar terms before relying on them.
- Use one term consistently for each concept.
- Prefer familiar, precise words over unnecessarily complicated alternatives.
- Preserve meaningful technical terms and distinctions.

### 7.4 Organize information around its purpose

- Separate explanations, tutorials, task instructions, and reference information where useful.
- Group related facts and avoid mixing policy, procedure, and rationale indiscriminately.
- Use headings, lists, tables, and visuals only when they improve understanding or retrieval.

### 7.5 Manage complexity

- Establish prerequisites before introducing dependent concepts.
- Present manageable units of information in a meaningful sequence.
- Use examples to connect abstractions to real situations.
- Make advanced information accessible without forcing it into the primary path.

### 7.6 Make action unambiguous

- Identify who or what performs the action.
- State what to do, when to do it, and why when rationale matters.
- State prerequisites, boundaries, exceptions, and expected results.
- Define measurable completion criteria for consequential work.

### 7.7 Maintain evidence and accuracy

- Distinguish verified facts, reported claims, assumptions, and unknowns.
- Do not substitute confidence for evidence.
- Preserve material uncertainty and competing explanations.
- Revise the conclusion when evidence changes.

### 7.8 Verify understanding and results

- Match verification effort to the cost of misunderstanding.
- Use check-back for precise instructions and Teach-Back for conceptual understanding.
- Use observation, tests, or independent review when actual execution matters.
- Correct the explanation or instruction if the recipient cannot use it as intended.

## 8. Practical templates

These templates are original adaptations. Use only the fields needed for the situation.

### 8.1 Clear explanation template

```markdown
# [Concept]

## What it is
[Define the concept in familiar terms.]

## Why it matters
[Explain its purpose or practical effect.]

## How it works
[Explain the relevant components and relationships.]

## When to use it
[Describe the conditions that make it useful.]

## Example
[Show a representative situation.]

## Limitations and exceptions
[Identify situations where the explanation does not apply.]
```

### 8.2 Procedure template

```markdown
# [Task]

## Objective
[State the result.]

## Before you start
[List prerequisites, permissions, and relevant warnings.]

## Steps
1. [Perform one clear action.]
2. [Perform the next action.]

## Expected result
[Describe what success looks like.]

## Verification
[Explain how to confirm the result.]

## Troubleshooting
[Describe common problems and safe recovery actions.]
```

### 8.3 Decision and status report template

```markdown
## Result / decision
[State the main point first.]

## Evidence
[Provide the facts supporting the result.]

## Assessment
[Explain the interpretation and relevant alternatives.]

## Uncertainty / limitations
[Identify unresolved issues that affect the decision.]

## Required action
[State the next action, owner, and deadline if applicable.]
```

### 8.4 Bounded task assignment template

```markdown
## Objective
[Define the parent outcome and the assigned contribution.]

## Source of truth
[Identify the authoritative evidence or state.]

## Scope and authority
[Specify permitted actions, boundaries, and non-goals.]

## Deliverables
[Describe the expected outputs.]

## Acceptance criteria
[Define observable completion conditions.]

## Verification
[Specify evidence, tests, and review requirements.]

## Stop conditions
[Identify completion, blockers, or approval boundaries.]
```

## 9. Quality and verification

Use this checklist before publishing a document or sending a consequential message. Apply only the relevant checks.

- [ ] The intended audience and objective are clear.
- [ ] The main point is easy to find.
- [ ] Essential information is present; irrelevant information is removed.
- [ ] Technical terms are defined and used consistently.
- [ ] Each sentence expresses a clear relationship or action.
- [ ] The structure matches the reader's needs.
- [ ] Necessary prerequisites appear before dependent instructions.
- [ ] Examples are accurate and representative.
- [ ] Numerical information includes appropriate units, conditions, and context.
- [ ] Facts, assumptions, recommendations, and uncertainties are distinguishable.
- [ ] Warnings, permissions, and important exceptions are visible.
- [ ] Instructions specify the actor, action, and expected result when needed.
- [ ] Consequential requirements have a suitable verification method.
- [ ] Accessibility needs are addressed.
- [ ] The recipient can find, understand, and use the information.

### How to assess communication effectiveness

Readability metrics can identify potentially difficult wording, but they cannot determine whether a message is correct or useful. Choose a test that reflects the intended outcome.

| Objective | Useful test |
|---|---|
| Find information | Ask a representative reader to locate a specific answer. |
| Understand a concept | Ask the reader to explain it and distinguish it from a similar concept. |
| Follow instructions | Observe the reader completing the task without unintended assistance. |
| Make a decision | Check whether the reader identifies the choices, evidence, risks, and constraints. |
| Execute a requirement | Inspect or test the resulting system against agreed acceptance criteria. |
| Transfer learning | Give a new situation that requires applying the same principle. |

## Conclusion

No single communication method solves every problem. Use language standards for precision, reader-centered frameworks for usability, documentation frameworks for structure, learning methods for comprehension, and verification protocols when the consequences justify them.

For general use, Plain Language is a flexible foundation. Add BLUF for decisions, Diátaxis and Information Mapping for documentation, cognitive-load-aware instructional methods for teaching, and explicit requirements and verification for consequential work.

The final measure is not how polished the communication appears. It is whether the intended recipient can understand and use it accurately.

---

## 10. MAPSL platform communication assessment

**Assessment date:** 2026-12-09  
**Status:** Advisory research notes; not adopted MAPSL policy, a new operating contract, or implementation authorization.

### 10.1 Executive conclusion

MAPSL does not need one universal writing style. It needs the right communication behavior at each boundary: human intent to task, task to worker, evidence to reviewer, runtime state to operator, and experience to future learning. The central objective is accurate, autonomous execution inside approved authority, not maximum brevity or the largest number of formal protocols.

The candidate already implements or describes many of the desirable communication principles. Its Agent-Grade Instructions (AGI) standard owns task readiness; the request compiler translates natural language into bounded work; its information architecture separates authority, facts, procedures and examples; and its handoffs and reviews bind evidence to work. Preserve those owners. External communication methods are useful lenses for improving these artifacts, not a justification for creating a second AGI standard.

**Highest-value opportunities:**

1. Use STE-inspired procedural language and NASA-style requirements to sharpen AGI task contracts, particularly conditional action, non-goals, verification and escalation.
2. Use Closed-Loop Communication for consequential cross-session dispatch, review and recovery, with identity, evidence access, current revision and returned result checked. A receipt is not approval.
3. Use BLUF and SBAR to present the next action, blocker, decision or completion to the operator without requiring the human to manage ordinary coordination.
4. Use Diátaxis, Information Mapping and progressive disclosure to improve onboarding, retrieval, context selection and operator views without duplicating authority.
5. Use Grice's Maxims, evidence attribution and structured counterarguments to improve THINK, research, Tenth Seat, emergence and learning. Do not constrain creative reasoning to a restricted vocabulary.

The observed wiki-publication retrospective makes coordination particularly important: a human repeatedly relayed assignments, evidence and reviews between sessions. The result was reliable but costly to coordinate. A writing rule alone cannot repair a broken transport route, missing evidence, stale subject or canonical state transition.

### 10.2 Evidence, scope and live-state reconciliation

Repository: [BigCatMellow/MAPSL](https://github.com/BigCatMellow/MAPSL).

| Surface | Revision or state retrieved on 2026-12-09 | Interpretation |
| --- | --- | --- |
| Default branch `main` | [6eab0d5](https://github.com/BigCatMellow/MAPSL/commit/6eab0d5dd65eac6b6f8f6e35d63eb76ab640f2d3) | Migration checkpoint; tree contains README and migration inventory, not the full candidate. |
| Main assessment baseline: `learning/dispatch-review-reliability` | [8e1b9d6](https://github.com/BigCatMellow/MAPSL/tree/8e1b9d697a3e817539833ad1e643e3f59febcf88) | Fuller successor candidate, including wiki, runtime, retrospective and proposed dispatch repair. |
| Framework integration | [d246353](https://github.com/BigCatMellow/MAPSL/tree/d246353d88c7dda11fb193516b165897570e4809) | Underlying framework candidate. |
| hcom team integration | [7b33ca0](https://github.com/BigCatMellow/MAPSL/tree/7b33ca0a4e1b9841285738f346a986ac9518724f) | Separate local Windows-first collaboration adapter branch. Assess separately; do not assume its rules were incorporated into the baseline. |
| Intrinsic inquiry | [d3751d72](https://github.com/BigCatMellow/MAPSL/tree/d3751d728579803445645253d47ba6d19ca90185) | Separate research candidate, explicitly not adopted. |
| Pull requests | [#1](https://github.com/BigCatMellow/MAPSL/pull/1), [#2](https://github.com/BigCatMellow/MAPSL/pull/2), [#3](https://github.com/BigCatMellow/MAPSL/pull/3), [#4](https://github.com/BigCatMellow/MAPSL/pull/4), [#5](https://github.com/BigCatMellow/MAPSL/pull/5), [#6](https://github.com/BigCatMellow/MAPSL/pull/6) | All six were open and unmerged when inspected. PR #6 targets the retrospective branch, not main. |

**VERIFIED:** GitHub branch and PR metadata, candidate file inventory, retrieved governance and method documents, template structures, roadmap and capability checklist, runtime guides, retrospective, and separate branch comparisons and selected documents. The candidate README and CURRENT record explicitly distinguish migration from accepted succession. The full checklist contains 80 capability rows grouped into six programs; this assessment maps their communication surfaces below.

**REPORTED:** Operational outcomes, independent-review judgments and prior test results described in the repository. The retrospective records inaccessible evidence, stale review, and misunderstanding of shared-account review eligibility; these are documented observations, not independently reproduced by this assessment.

**ASSUMED:** The proposed communication refinements will improve comprehension or reduce human relay. Their actual effect on task performance remains a testable hypothesis.

**UNKNOWN:** Production adoption, current live local SQLite/hcom state, comparative agent effectiveness and token/time savings. No runtime execution, code-level security audit, full line-by-line audit of every runtime source/test, independent reviewer or empirical communication experiment was performed. This is a platform-wide architectural and artifact assessment, not a new runtime acceptance audit. All 24 playbook files (including the index), all template families and all six capability groups are mapped; for many playbooks and templates inspection was by opening text, headings and representative excerpts rather than exhaustive semantic review. Branches may change after this date.

**Authority:** Follow the target project's own instructions. In the MAPSL repository, AGENTS.md owns global rules; the approved roadmap and task narrow scope; canonical state owns live facts; playbooks own subordinate methods; templates and notes are not new authority. The candidate's own contract protection requires explicit authorization and high-risk review for substantive AGENTS.md changes. Nothing in this guide changes that.

### 10.3 The communication boundaries MAPSL must handle

| Boundary | Recipient needs | Best communication methods | What must remain authoritative |
| --- | --- | --- | --- |
| Human → orchestration operator | Intended result, authority, constraints, subjective preferences | Plain Language, BLUF, Grice, selective Teach-Back | Human-approved objective and scope |
| Operator → task contract | Observable outcome, precise boundaries, proof, recovery | NASA requirements, STE-inspired language, Information Mapping | Existing AGI and task contract |
| Task → worker | Applicable instructions and inputs without irrelevant history | Progressive disclosure, pre-training, STE, structured schema | Canonical task and applicable target instructions |
| Worker → operator | Result, exceptions, evidence, next integration action | BLUF, SBAR, closed loop | Returned artifacts and verified canonical state |
| Author → independent reviewer | Exact subject, acceptance criteria, accessible evidence | NASA, closed loop, Information Mapping | Review binding and independence rules |
| Reviewer → operator | Verdict, criterion-level evidence, blocking findings | BLUF, SBAR, Grice, Pyramid | Canonical review and exact reviewed revision |
| Runtime → agent/operator | Actual state, causal wait reason, next eligible action | Controlled vocabulary, Plain Language, progressive disclosure | TaskStore, policy and bound evidence |
| Incident → learning | Observed failure, root cause, safeguard, replay | SBAR, worked examples, Grice | Incident and regression evidence; approved changes |
| New user → platform | Mental model, safe first task, help route | Diátaxis, Mayer, minimalist instruction, worked examples | Existing canonical contract and documentation owners |

A useful design distinction: human-facing text should optimize comprehension; agent-facing operational instructions should optimize unambiguous action; machine-facing records should optimize typed validity and deterministic checking. None of these substitutes for another.

### 10.4 Detailed playbook-by-playbook assessment

Sources below are paths at the pinned [assessment baseline](https://github.com/BigCatMellow/MAPSL/tree/8e1b9d697a3e817539833ad1e643e3f59febcf88). The proposed application belongs to the named owner, if authorized; do not create parallel documents containing copies of the method. **Priority** means potential communication benefit, not an approved implementation order or a finding of a confirmed defect.

| Owner / playbook | Existing communication responsibility | Best-fit methods and specific improvement | Priority |
| --- | --- | --- | --- |
| `AGENTS.md` (global contract) | Precedence, authority, ownership, anti-sprawl, continuation | STE-inspired normative sentences; NASA-style conditions; Information Mapping. Keep rule, actor, condition, consequence and exception together. Retain exact semantics and defined normative words; examples remain subordinate. | High consequence; change only under explicit contract authority |
| `playbook/INDEX.md` | Route by trigger and boundary, one relevant method | Diátaxis and Information Mapping. Keep trigger → route → non-goal; measure wrong-route choices and reading cost. Do not expand it into a handbook. | Medium |
| `AGI_STANDARD.md` | Ten core fields, seven readiness tests, artifact-specific AGI | NASA-style requirements and STE. Use observable pass/fail, a named actor and IF/THEN recovery, plus worked examples of ambiguous versus ready tasks. Fresh-Agent and No-Guess tests already serve comprehension verification. | High |
| `REQUEST_COMPILATION.md` | Convert a concise request into inherited task scope | Plain Language, BLUF, Grice, NASA. Recover live referents; distinguish explicit intent from inferred implementation; only ask for genuine unresolved authority/preference. Keep output in existing fields. | High |
| `PROJECT_BOOTSTRAP.md` | PLAN, backward planning, minimum project brain | Pyramid, NASA, progressive disclosure. Put finished result and proof first; establish constraints, then dependent milestones; expose only the planning detail needed now. | High |
| `ROADMAP_AND_PROJECTUPDATER.md` | Backward plan, phases, Definition of DONE | Pyramid and Information Mapping, NASA. For each stage, state outcome, dependency and exit evidence, not just an activity list. Link decisions and current task state rather than copying them. | High |
| `PROGRAM_STEERING.md` | Pick the highest-value eligible next task | BLUF, Pyramid, Grice. State selected action and outcome contribution, material alternatives and evidence, then proceed. Do not make a selection report for each trivial choice. | Medium |
| `ROADMAP_TRAJECTORY_CHECK.md` | Reconcile roadmap with accumulated results, friction, handoffs, emergence | BLUF, SBAR, Information Mapping. Lead with on-track/off-track and decision; distinguish actual status from forecast, reconcile successor evidence and named obligations. | High |
| `TASK_LIFECYCLE.md` | Shape, claim, verify, review, continue and stop | STE, NASA, closed loop. Make the state transition, precondition, actor and stop/failure branch unmistakable; display owner and next action. Never infer DONE from a verbal update. | High |
| `HELPERS_AND_COMMUNICATION.md` | Bounded delegation, internal-first questions, acknowledgement and review freshness | Closed loop, STE, BLUF. Existing PR #6 changes already address access/receipt/revision. Improve the shape of consequential requests and returns, test the actual transport, and recover rather than repeating unreceived messages. | Highest |
| `EXECUTION_INTEGRITY.md` | Reconstructable context, typed failures, independence, evidence | NASA, Information Mapping, Grice. Keep expected vs observed outcome, exact run/revision, inputs, and failure class separate. Distinguish claim from verified fact; diagnostics never authorize repair. | High |
| `DECISIONS_AND_SAFETY.md` | THINK, decision ladder, inherited authority, destructive actions | Grice, Pyramid, SBAR, closed loop for true authorization. Express question, evidence, competing hypotheses, decision and residual uncertainty. Do not force THINK into STE syntax or use a confirmation loop for routine in-scope decisions. | High |
| `RISK_AND_CHANGE.md` | Risk-proportional checks and rollback | SBAR, NASA. Describe hazard → trigger → consequence → mitigation → verification; make rollback conditions concrete and operator decisions visible. | High |
| `RESEARCH.md` | Research before architecture | Grice, Pyramid, Information Mapping. Claim/evidence/source quality/open uncertainty; lead with answer and design consequence. Avoid long source dumps or artificially certain summaries. | High |
| `TENTH_SEAT_REVIEW.md` | Strongest opposing case for narrow consensus triggers | Grice, Pyramid, worked examples. State the actual disputed claim, weakest assumption, falsifiable alternative, evidence for/against and reopening condition. No mandatory manufactured disagreement outside triggers. | High |
| `EMERGENCE.md` | Imagine → capture → promote; divergent discovery | Progressive disclosure, Grice, Pyramid at promotion. Allow rich exploratory prose during Imagine; capture a short evidence-linked insight; present value, risk and proof before a promotion decision. Do not turn insight into assignment. | High |
| `REPAIR_AND_LEARNING.md` | Capture qualifying friction, classify, prevent recurrence, verify | SBAR, Information Mapping, NASA, worked examples. Separate failure signal from causal hypothesis; a recurrence needs a mechanical countermeasure and live verification, not another reminder. | High |
| `INFORMATION_CLASSES.md` | Distinguish types of authority, inputs, knowledge, Skills, flows, tools, examples | Controlled vocabulary, pre-training, Information Mapping. Show contrasting examples and explicit non-equivalence; do not flatten instructions and observations into undifferentiated context. | High |
| `INFORMATION_LIFECYCLE.md` | Active, superseded and archived information; routing maintenance | Information Mapping, progressive disclosure, Plain Language. Visible temporal status plus owner/successor link; preserve source and current implication; do not load history by default. | High |
| `SPIDERWEB_AUDIT.md` | Meaningful links, provenance and fresh-agent traversal | Information Mapping, Diátaxis, worked traversal examples. Test whether an agent reaches the correct owner, disposition and evidence, not whether a graph has more edges. | Medium-high |
| `MODEL_CAPABILITY_ROUTING.md` | Match worker capabilities, effort and context to envelope | Progressive disclosure, NASA, controlled vocabulary. Use exact worker class and capability labels; explain unmet eligibility conditions and fallback; avoid claiming competence from name or cost alone. | High |
| `PROVIDER_AND_TOOL_GUIDANCE.md` | Provider-specific instructions without authority coupling | Diátaxis, STE for commands, Plain Language, worked examples. Separate provider facts, MAPSL translation and examples; version-sensitive notes need source/date and applicability. | Medium |
| `CONTROL_PLANE.md` | SQLite task truth, LangGraph recommendation, RnS recovery, hcom transport | Pre-training, Information Mapping, Mayer spatial contiguity. Teach component roles and non-roles first; diagram authoritative flow and state boundaries; use precise recovery messages. | High |
| `WORKTREE_ISOLATION.md` | Safe isolated writable lanes and revision caveats | STE, NASA, worked examples. Ordered commands with prerequisites, expected observations and failure branches; distinguish safe inspection from commands that modify shared state. | High |
| `SIMULATION_DESIGN.md` | Controlled tests of the project brain | Worked examples, Teach-Back adaptations, NASA. Define role, input, expected decision and observable failure, then test independent task performance without giving away answers. | High |
| `SOURCE_CATALOG.md` | Historical source audit and provenance | Information Mapping, controlled labels, Grice. Preserve active/reference/retired distinctions and pin evidence; avoid treating historical records as new instructions. | Medium |

**Important existing strength:** AGI is not merely a writing convention. The retrieved standard defines core outcomes, accountability, sources, preconditions, scope, authority, acceptance, evidence, review and recovery. External requirements-writing guidance should improve wording and examples within that structure, not add another readiness gate or duplicate the ten fields.

### 10.5 Templates and work records: where each technique should be used

| Existing artifact family | Use the following communication pattern | Concrete refinement or verification |
| --- | --- | --- |
| `templates/project-brief.md` | BLUF + Pyramid + NASA | Goal and observable finished result prominent; source reality, non-goals, proof and uncertainty below. |
| `templates/roadmap.md` | Pyramid + Information Mapping + NASA | Parent outcome → phase exit → task dependency; separate authorization revision and progress. |
| `templates/task.md` | STE + NASA + Information Mapping | Action verbs, testable criteria, explicit may/must-not change, conditional recovery and exact review subject. |
| `templates/task-contract.example.json` | Typed controlled vocabulary + NASA | Validate existing enums, inputs and required fields; do not add informal aliases or new schema keys solely for writing style. |
| `templates/agi-check.md` | NASA + closed-loop comprehension | Pass/fail/N/A with evidence location; verify a fresh worker can correctly derive the outcome and authority, not repeat the text. |
| `templates/context-packet.md` | Progressive disclosure + pre-training | Required first; optional only on trigger; excluded reason and staleness check; source class stays intact. |
| `templates/worker-profiles.example.json` | Controlled vocabulary + Information Mapping | Capability, risk, mutation and review eligibility should be distinct typed facts; a label alone does not prove eligibility. |
| `templates/handoff.md` and `work/handoffs/` | Closed loop + BLUF + SBAR | Keep actual lifecycle receipt separate from work status. Lead with work state and next action; retain exact evidence, not-completed work and don't-redo conditions. |
| `templates/review.md` | BLUF + NASA + Grice | Exact reviewed subject, verdict, criteria checked, reproducible finding and reviewer limits. Distinguish independent review from GitHub merge permission. |
| `templates/review-evidence.md` | Controlled labels + exact machine-readable evidence | Preserve verifier-owned keys and full SHA; a prose approval cannot replace eligible evidence. |
| `templates/decision.md` | BLUF + Pyramid | Decision first; concise tradeoff, evidence and consequence; link supersession. |
| `templates/research-brief.md` | Grice + Pyramid + Information Mapping | Question, answer, primary evidence, confidence and unresolved limitations; source locator and date matter. |
| `templates/risk-register.md` | SBAR + NASA | Concrete hazard, trigger, owner, mitigation and rollback. Avoid generic risk descriptions with no actionable consequence. |
| `templates/repair-record.md` | SBAR + NASA + worked example | Observed symptom, causal evidence, repair/proposal, replay and prevention; distinguish reproduced fix from suggested fix. |
| `templates/retrospective.md` | BLUF + Grice + Information Mapping | Outcome quality and process cost separately; retain/change/stop based on evidence, not a self-scored claim of success. |
| `templates/portable-deployment/target-task.md` | STE + NASA + Plain Language | Target instructions outrank imported methods; observable proof, scope, status and escalation should map to the target's real work. |
| `templates/portable-deployment/target-roadmap.md` | Information Mapping + BLUF | Evidence-linked owning task, blocker/next action; no parallel central MAPSL backlog. |
| `templates/portable-deployment/target-review-evidence.md` | NASA + closed loop | Exact subject, independent reviewer, verification and residual risk; choose identity/subject fields consistent with the target's actual review control. |
| `work/coordination/FRICTION_LOG.md` | SBAR + Grice | One qualifying signal per entry, reproducible evidence and recurrence countermeasure. Do not log routine trivia. |
| `state/CURRENT.md`, `work/README.md`, roadmap routers | BLUF + progressive disclosure | Parent outcome, current blocker and next action; direct links to canonical evidence and live GitHub state. Navigation is not a second status ledger. |
| `work/reviews/`, `work/evals/`, `work/regression-cases/`, `work/security/` | Information Mapping + NASA + Grice | Distinguish review evidence, evaluation inputs, expected/actual outcomes, and threat models; provenance, version and limits must be findable. |

### 10.6 Runtime and capability coverage

The pinned [runtime guide](https://github.com/BigCatMellow/MAPSL/blob/8e1b9d697a3e817539833ad1e643e3f59febcf88/runtime/README.md) describes TaskStore, routing, flow start, context/Skills, environment/integrity, handoff, review and release. The [capability checklist](https://github.com/BigCatMellow/MAPSL/blob/8e1b9d697a3e817539833ad1e643e3f59febcf88/work/roadmaps/CAPABILITY_CHECKLIST.md) owns the detailed source status, successor evidence and finish test. The groupings below cover all 80 listed capability IDs; grouping is a communication design assessment, not a claim every feature is operational or needs code changes.

| Capability IDs | Communication surface and best method | What better communication should accomplish |
| --- | --- | --- |
| **Direction and continuity:** 6.1, 6.7, 6.19, 6.20, 6.21, 6.34 | Task truth, waits, helper continuity, no-progress advisories, flows, mission concept: controlled vocabulary, BLUF, SBAR, closed loop | Explain real ownership and why an action waits, distinguish advisory stall from proven failure, carry next action and conditions across sessions. Do not implement a mission object just to improve wording. |
| **Execution:** H1–H6, 6.2–6.6, 6.15 | Harness/ACI result envelopes, adapters, hooks, immediate checks, run/session lineage, harness/compute separation: typed contracts, STE, NASA | Separate requested action, actual result, validation, side effects and lineage. A transport success is not task success. Reject invalid result shapes with actionable typed reasons. |
| **Environment:** E1–E7, 6.13, 6.14, 6.16, 6.17 | Environment specification, fingerprints, run binding, validation, recovery and isolation: STE, worked examples, SBAR | Show expected/observed mismatch, compatibility status, permitted next step and rollback. Never tell a worker to resume solely because a session exists. |
| **Safety:** SEC1–SEC7, 6.18, 6.22–6.26 | Threat taxonomy, hooks, supply chain, memory security, credentials, adversarial corpus, review binding, least privilege, run records: controlled vocabulary, NASA, closed loop, Grice | Make trust class, authority source, scope, denial, reviewer eligibility and evidence revision explicit. Keep credentials out of prompts and human status where not needed. |
| **Reasoning and context:** S1–S7, 6.8–6.12, 6.33 | Information classes, Skills provenance/format/catalog/gates/routing, context builder, context budgets, capability packs, retrieval: Information Mapping, progressive disclosure, Mayer pre-training, Grice | Select minimal sufficient trusted context by task and worker; explain why an item is included, optional, excluded or quarantined. Do not mistake relevance for authority. Evaluate any semantic retrieval change against missed required information and unsafe promotion. |
| **Learning and evaluation:** L1–L9, 6.27–6.32 | Run records, incident taxonomy, frozen cases, three-layer evaluation, experiments, operational learning, harness configuration, controlled refinement, time-travel: SBAR, NASA, worked examples, Grice | Keep observed outcome, hypothesis, evaluated intervention and approval distinct. Preserve revision/config identity and source provenance; use repeatable evidence to judge improvement, not stylistic polish. |
| **Usability and portability:** D0–D6 (including D2a, D2b, D2c), 6.35 | Portability audit, installer, file conventions, sibling-clone adapter, pilot planning, stack-specific onboarding, cross-project review/CI, fleet: Diátaxis, Plain Language, STE, minimalist instruction, worked examples | A fresh operator can identify target authority, preview installation, follow a safe first task, verify result and recover without a human guide. Do not require an external pilot merely to finish documentation. |

#### Runtime-specific interface recommendations

| Runtime surface | Proposed presentation behavior |
| --- | --- |
| `runtime/state/`, `runtime/status.py`, `runtime/wait_projection.py` | Keep canonical state labels. Present state + cause + exact dependency + eligible next action, with evidence pointer when useful. Render a human-friendly explanation from the same snapshot, not a new state store. |
| `runtime/routing/`, `runtime/decision/` | Give the selected eligible action and decisive reasons; expose alternatives only for material decisions. Jev semantic judgments are bounded by deterministic eligibility; prose never authorizes an ineligible task. |
| `runtime/context_builder.py`, `context_delivery.py`, `context_evidence.py`, `runtime/skills/` | Preserve authority/required/guidance separation; show essential inputs first, optional context by trigger. Evidence/provenance needs to survive compaction. |
| `runtime/flow_start.py`, `run_record.py`, `runtime/harness/`, `runtime/environment/`, `runtime/integrity/` | Use typed result envelopes; distinguish startup refusal, launch failure, successful claim and completed work. Record environment identity, run ID and check results where relevant. |
| `runtime/flow_handoff.py`, `runtime/flow_review.py`, `runtime/flow_release_check.py` | Explain exact subject and phase, outstanding criteria and permitted transition. A successful review receipt does not imply release, deployment or merge authority. |
| `runtime/communication/`, `runtime/helpers/`, `runtime/recovery/` | Closed-loop consequential messaging: correlation/identity, accessible inputs, receipt, result and canonical reconciliation. RnS recovers existing active sessions only; do not use a message as a claim or a liveness signal as proof of progress. |
| `runtime/policy/`, `runtime/trust.py`, `runtime/text_redaction.py` | Clear denial reason plus safe next step; preserve untrusted content as data and minimize secrets. A language model's paraphrase must not weaken policy. |
| `runtime/evaluation/`, `runtime/operational_learning.py`, `runtime/incident_taxonomy.py`, `runtime/outcome_lesson_candidate.py` | Evidence-linked learning record with source freshness, failure type, proposed correction, measured outcome and disposition. Guidance remains guidance, not authority. |
| `scripts/`, `tools/`, `.github/workflows/` | Actionable diagnostics: failed check, subject, observed vs expected, safe remediation route. Verify exact subject and check semantics. `check_dispatch_freshness.py`, `check_handoff_receipts.py`, `check_review_evidence.py` and related checks already provide natural integration points; do not infer a need for more tooling without reproduced gaps. |

For a machine-facing schema, JSON with validated types/enums and canonical transitions is a stronger communication mechanism than a restricted English sentence. A natural-language explanation should be a faithful derived view of the same fields. Attempto Controlled English can be useful in a narrow research experiment for logic-heavy contracts, but there is no demonstrated need to introduce a new parser or formal logic language across MAPSL.

### 10.7 Wiki, onboarding, setup and developer documentation

Sources: [FIRST_RUN](https://github.com/BigCatMellow/MAPSL/blob/8e1b9d697a3e817539833ad1e643e3f59febcf88/docs/FIRST_RUN.md), [FRESH_INSTALL](https://github.com/BigCatMellow/MAPSL/blob/8e1b9d697a3e817539833ad1e643e3f59febcf88/docs/FRESH_INSTALL.md), [CONTROL_PLANE_SETUP](https://github.com/BigCatMellow/MAPSL/blob/8e1b9d697a3e817539833ad1e643e3f59febcf88/docs/CONTROL_PLANE_SETUP.md), [CHECKS_AND_BALANCES](https://github.com/BigCatMellow/MAPSL/blob/8e1b9d697a3e817539833ad1e643e3f59febcf88/docs/CHECKS_AND_BALANCES.md), [wiki source](https://github.com/BigCatMellow/MAPSL/tree/8e1b9d697a3e817539833ad1e643e3f59febcf88/docs/wiki).

Diátaxis is the strongest overall fit for the documentation surface. MAPSL already separates a minimal first-run route from an optional wiki. Improve reader paths before adding more content. The wiki should teach, explain and route to owners; it should not create a second normative contract or mutable capability backlog.

| Documentation surface | Diátaxis category / communication method | Application |
| --- | --- | --- |
| `README.md`, `Home.md`, `What-MAPS_L-Is.md` | Orientation; BLUF, Plain Language, pre-training | What it does, when to use method-only/orchestration/runtime, what it does not authorize, current candidate status and one entry route. |
| `FIRST_RUN.md`, `First-Task-Walkthrough.md` | Tutorial; minimalism, worked example, Mayer | One real bounded task from intent to verified completion. Explain owner, scope and evidence before the walkthrough; stop when the user can operate. |
| `FRESH_INSTALL.md`, `CONTROL_PLANE_SETUP.md` | How-to; STE, worked examples | Separate preview and apply, prerequisites per environment, commands, expected output and recovery. Avoid implying optional hcom is required. |
| `Methods-and-Protocols.md`, `Task,-Run-and-Flow-Lifecycle.md` | Reference/explanation; controlled vocabulary, Information Mapping | State transition and method triggers; cite canonical method. Separate examples from rules. |
| `Orchestration-and-Worker-Routing.md`, `Runtime-Architecture-and-Controls.md`, `Execution,-Recovery-and-Worktrees.md` | Explanation; Mayer, pre-training, diagrams | Explain who owns truth, who recommends, who transports, and who can mutate. Put failure and recovery beside the relevant path. |
| `Context,-Memory,-Skills-and-Capabilities.md`, `Spiderweb-and-Information-Architecture.md` | Explanation/reference; progressive disclosure | Distinguish classes and provenance before retrieval mechanisms; direct routes to context/Skill owner. |
| `Review,-Authority-and-Merge-Safety.md`, `CHECKS_AND_BALANCES.md` | How-to/reference; STE, NASA, closed loop | Separate review, authorization, release, merge and cutover; avoid overstating gate enforcement. |
| `Emergence,-Triage-and-Learning.md`, `Evaluation-and-Controlled-Improvement.md`, `Work-System-and-Research.md` | Explanation/reference; worked examples, Grice | Show a real incident becoming a verified safeguard; show research proposals remaining unadopted until disposition. |
| `Capability-Status.md` | Reference; Information Mapping | Existing capability states, dated snapshot and verification route; live checklist is the owner. |
| `Operator-and-Developer-Tools.md`, `Development.md` | How-to/reference; STE + progressive disclosure | Task-specific command examples, expected result, live-state recovery and diagnosis. |
| `Design-History-and-Recovered-Ideas.md` | Explanation/history; Grice, Information Mapping | Retained idea vs active behavior, pinned history and successor decision. |
| `_Sidebar.md`, work and playbook indexes | Navigation; Information Mapping | Organize by reader intent. Ensure direct route to authority and evidence; test retrieval rather than count links. |

A reader does not need every architecture concept to perform a simple task. A maintainer debugging a recovery race does need technical reference and precise state semantics. Keep these routes distinct.

### 10.8 hcom collaboration integration: separate branch assessment

Sources: [integration README](https://github.com/BigCatMellow/MAPSL/blob/7b33ca0a4e1b9841285738f346a986ac9518724f/integrations/hcom/README.md), [protocol](https://github.com/BigCatMellow/MAPSL/blob/7b33ca0a4e1b9841285738f346a986ac9518724f/integrations/hcom/chat/maps/PROTOCOL.md), [team charter](https://github.com/BigCatMellow/MAPSL/blob/7b33ca0a4e1b9841285738f346a986ac9518724f/integrations/hcom/control/TEAM.md), [accountability](https://github.com/BigCatMellow/MAPSL/blob/7b33ca0a4e1b9841285738f346a986ac9518724f/integrations/hcom/control/ACCOUNTABILITY.md), [continuity](https://github.com/BigCatMellow/MAPSL/blob/7b33ca0a4e1b9841285738f346a986ac9518724f/integrations/hcom/control/CONTINUITY.md), [learning](https://github.com/BigCatMellow/MAPSL/blob/7b33ca0a4e1b9841285738f346a986ac9518724f/integrations/hcom/control/LEARNING.md).

The branch describes a local Windows-first Claude Code/Codex team, chat window, role binding, board, Needs-you inbox, activity, document and task inspector, save points and responsibility map. It explicitly describes hcom as transport and TaskStore as task truth. This surface is an especially natural place to apply communication design because it is the interface between the human, workers and canonical task records.

| Integration area | Best methods | Specific behavior to test |
| --- | --- | --- |
| Team charter, role briefs and responsibility map | Information Mapping, STE, pre-training | LEAD, WORKER and REVIEWER have clear responsibility and non-goals; explicit role binding and canonical claim determine action, not a chat label alone. |
| Chat and message-to-task actions | BLUF, request compilation, closed loop | Distinguish a question, suggestion, request, assignment, receipt and returned result. Creating a task from chat must respect the inherited envelope. |
| Needs-you inbox | BLUF + SBAR | Present required human decision, reason internal resolution is insufficient, options, recommendation, consequence and evidence. Suppress routine agent traffic; do not hide actual authority boundaries. |
| Kanban/activity/inspector | Progressive disclosure, Information Mapping | At a glance: outcome, owner, status, dependency; expand evidence, messages and review detail when needed. Clearly label derived view and source. |
| Save points and `maps resume` | BLUF + closed loop | Resume from verified facts, exact next action and known partial work. Confirm current ownership, scope and evidence before continuing. A saved note is not a fresh claim. |
| Accountability and backup roles | NASA + controlled terminology | Make responsibility and handover conditions precise. Verify lease, fencing and authority before any failover. |
| Team learning and friction | SBAR + worked examples | Friction observation → verified countermeasure → recurrence check; no promotion of chat suggestions into operating authority. |
| Installation and global role-loading hooks | STE + Diátaxis | Separate preview, install and cleanup; distinguish target instructions from global invocation adapter. Test discovery and avoid repeated load of unnecessary context. |

**Potential design tension requiring verification, not an asserted bug:** ACCOUNTABILITY describes automatic LEAD stand-in takeover after 15 minutes down; CONTINUITY describes periodic saves renewing a 30-minute lease. Role failover and task claim transfer are different. The displayed team instruction must never imply that timing or a chat message alone can authorize an incompatible canonical ownership transition. Likewise the team reading list is substantially longer than MAPSL's ordinary one-method route; test whether each load is necessary or can be deferred without loss of safety. No adapter code or local transport run was exercised in this review.

### 10.9 THINK, PLAN, emergence and intrinsic-inquiry research

Source: [intrinsic-inquiry research candidate](https://github.com/BigCatMellow/MAPSL/blob/d3751d728579803445645253d47ba6d19ca90185/work/research/2026-12-03-intrinsic-inquiry.md) (PR #4). It defines functional inquiry as bounded, evidence-triggered question generation, not independent terminal goals. The work is proposed research; scripted development results are not proof of agent performance.

Communication must change with the reasoning phase:

- **THINK / divergence:** Use ordinary expressive language, concrete examples, analogies and opposing hypotheses. Grice's quality and relevance principles apply to claims, but do not prematurely eliminate uncertainty or competing possibilities.
- **PLAN / convergence:** Use Pyramid, NASA and Information Mapping to select the goal, dependencies, evidence, scope and next action. Keep plans revisable when new evidence changes assumptions.
- **Emergence / capture:** Capture observation, possible value, source and potential test cheaply. Separate idea from approved work. Progressive disclosure allows deferred research rather than compulsory elaboration.
- **Promotion / decision:** Use BLUF and a concise evidence-based argument with alternatives and failure modes. The owner may decide only inside approved authority.
- **Intrinsic inquiry experiments:** Use falsifiable hypotheses, paired tasks, matched budgets and held-out situations. Score useful novel questions, verified findings, parent completion, scope adherence and unnecessary effort. Do not score merely how many ideas were generated or how polished the written reports are.

The distinction between exploratory and executable language is essential. Applying strict STE throughout THINK could remove useful expressiveness; using unbounded exploratory language for a destructive action or review verdict is equally inappropriate.

### 10.10 Suitability of all 23 communication methods for MAPSL

Not every method deserves adoption. The table maps each method described in sections 1–4 to its strongest use or explains why it is a poor default. These are recommendations, not claims of formal compliance or endorsements of external commercial methodologies.

| Method | MAPSL suitability | Best specific use | Important boundary |
| --- | --- | --- | --- |
| ASD-STE100 | High, as an influence | AGI procedures, worktree instructions, recovery, conditional safety rules | Preserve exact technical terminology and exceptions. Do not claim formal STE compliance without dictionary/rule checking. |
| ISO 24495-1 Plain Language | High | Operator updates, first-run material, UI labels, decision requests | A reader must find, understand and use information; simplicity must not erase the proof or authority boundary. |
| Caterpillar Technical English | Selective | Maintenance-style procedures and troubleshooting commands | Similar role to STE; no benefit from enforcing both vocabulary systems. |
| Basic English | Low | Introductory explanations for nontechnical or multilingual users | A restricted everyday vocabulary is unsuitable for exact software identifiers, policy and architectural terms. |
| Attempto Controlled English | Experimental | Small logic-heavy requirement or ambiguity study | Existing typed JSON, policy checks and schemas are preferred; no new parser without demonstrated benefit. |
| Global English | Medium | International-facing wiki, operator documentation, provider-neutral descriptions | Avoid idioms, ambiguous pronouns and locale-dependent assumptions. Do not translate code identifiers. |
| CDC Clear Communication Index | Medium, adapt selectively | Evaluate operator decision notices and onboarding pages | Health-specific scoring is not directly validated for AI-agent task contracts. Adapt its main-message and actionability checks, not its numerical score. |
| BLUF | High | Current state, completion, review verdict, blocker, authorization request | Keep rationale, evidence and limits available. Do not put a false definitive conclusion ahead of uncertain evidence. |
| Pyramid Principle | High | Architecture decisions, research conclusions, roadmap plans, minority reports | Support conclusions with evidence; avoid selecting evidence only to defend the initial answer. |
| Information Mapping | High | Context packets, navigation, references, structured task and review records | One concept, one owner. Do not impose a proprietary template or duplicate records. |
| Diátaxis | High | Wiki, first-run/tutorial, install/how-to, runtime explanation and reference | Respect reader intent and source ownership; not a second policy hierarchy. |
| Cognitive Load Theory | High, human-facing; hypothesis for agents | Operator interfaces, new-user orientation, presentation of prerequisites | Human working-memory findings cannot be assumed to quantify LLM performance. Test agent effects directly. |
| Mayer's Multimedia Learning Principles | High for onboarding | Runtime architecture diagrams, walkthrough, pre-training, signaling | Use visuals where they explain relationships; omit decorative diagrams. Human evidence does not establish model performance. |
| Progressive Disclosure | High | Context Builder, Skill selection, status details, conditional AGI extensions | Mandatory authority, risks and prerequisites must not be hidden as optional context. |
| Carroll's Minimalist Instruction | Medium-high | First task, setup walkthrough, portable target onboarding | A real task can teach faster than exhaustive reading; retain necessary warnings and verification. |
| Worked Example Method | High | Task shaping, review, recovery, worktree and simulation examples | Example must be correct, current and explicitly illustrative; use separate held-out evaluation tasks. |
| Easy-to-Read (E2R) | Selective | Accessible summaries for human users who benefit from simplified text | Do not replace the canonical technical details or claim formal accessibility conformance without assessment. |
| Feynman Technique | Medium | Explain architecture or identify conceptual gaps in THINK/research | A fluent explanation is not proof of correctness or actual capability. |
| Grice's Maxims | High | All human/agent prose, especially research, reviews, decision rationale and handoffs | Provide necessary information and distinguish evidence from inference. Do not make brevity an absolute rule. |
| SBAR | High | Incidents, blocked work, risk, Needs-you and recovery | State the actual condition, relevant background, assessment and recommended next step; not an authorization token. |
| Closed-Loop Communication | Highest for consequential delegation | Dispatch, evidence access, review, handoff, recovery of absent receipts | Require actual receiving identity and durable correlation where material. Do not require acknowledgements for every casual message. |
| Teach-Back | Selective, especially fresh-agent tests | Onboarding, AGI readiness, cross-session comprehension when stakes justify it | For agents, prefer independent behavior on a fresh task or a critical-scope restatement to rote paraphrase. No additional human approval for routine work. |
| NASA Requirements Writing | High | Task contracts, roadmap finish tests, acceptance criteria, safety constraints, verification | Use observable behavior, conditions and verification; requirements do not grant permission and need not prescribe implementation unnecessarily. |

### 10.11 Concrete before-and-after examples

These examples are hypothetical renderings of existing MAPSL fields, not new task assignments, schema changes or rules. Revision IDs and paths in angle brackets are placeholders to be replaced with live evidence.

#### A. Human request → AGI-ready work

Unclear assignment: “Fix the review process and make sure it works.”

Better, using request compilation, STE and NASA-style requirements:

```text
Outcome: The freshness check rejects a returned review for a different
substantive revision.
Source: Inspect the existing check and its current tests before editing.
Allowed outputs: The named check and its regression tests only.
Non-goal: Do not change review eligibility, merge authority or global policy.
Acceptance:
- A matching full revision passes.
- A mismatched revision is rejected as current approval.
- A missing/invalid revision does not pass.
Verification: Run the named regression tests and preserve the result.
Review: Obtain independent review if required by the approved risk tier.
Recovery: If the existing contract cannot express the case, inspect the
canonical owner before proposing a change. Escalate only if scope must expand.
```

The outcome is clear without dictating the implementation. The actual permission envelope, exact paths, dependencies and check semantics must come from the task and live state, not this example.

#### B. Consequential dispatch → receipt → result

Use the existing task/review fields and communication route. Do not invent a second queue or canonical dispatch ledger.

```text
ASSIGNMENT: Review <task> at <full substantive SHA>.
Scope: Review the listed acceptance criteria; no implementation edits.
Evidence: <accessible artifact and verification record>.
Return: Verdict, findings, exact subject, evidence inspected and limits.
Receipt: Confirm access to the exact subject and working return route.
Fallback: If evidence is inaccessible, report the missing item and stop
that review; the operator recovers the input or reassigns.
```

A useful receipt: “I can open the exact revision and evidence. I will return the review on the named route. I have not begun reviewing yet.”

A useful result: “CHANGES_REQUESTED — subject `<full SHA>`. Criterion 2 fails under the named reproduction. Evidence: `<path/result>`. No implementation edits. Other criteria checked are listed in the review.”

The operator compares the returned subject to the live substantive revision, inspects the evidence and reconciles the review in its canonical state. If the revision changed, preserve the older result as history and request only necessary re-review. Acknowledged does not mean reviewed; reviewed does not mean merged.

#### C. Status update or human decision request

Weak: “I've been trying multiple fixes, and there are still issues. Should I keep going?”

BLUF for in-scope work:

```text
State: ACTIVE. Criterion 1 passes; criterion 2 still fails.
Evidence: <test result>.
Next: Reproduce the failure using the existing fixture, then fix in scope.
Human action: None.
```

SBAR for a genuine boundary:

```text
Decision required: Authorize a change to <protected authority surface>.
Situation: The in-scope correction cannot meet criterion 2 under the
current contract.
Background: <approved scope and reproduced evidence>.
Assessment: Option A preserves the contract but leaves the limitation;
Option B resolves it and changes the authority surface.
Recommendation: <preferred option and tradeoff>.
Without approval: Keep the protected surface unchanged; finish any remaining
safe in-scope work.
```

No human approval should be requested merely to continue a child task that is already authorized.

#### D. Evidence and learning

Weak: “The agents failed to communicate. Tell them to be more careful.”

Better:

```text
Observation: The receiving reviewer could not open the assigned artifact.
Evidence: <actual failure and message/receipt reference>.
Consequence: Human relay and repeated dispatch were required.
Cause: Access/route mismatch is supported; exact transport failure remains
UNKNOWN unless reproduced.
Countermeasure: Reuse dispatch readiness fields to confirm access and a
working return route before relying on the assignment.
Recurrence safeguard: If the same pattern repeats, test an enforced check or
adapter-level recovery on the actual failing path.
Verification: A fresh reviewer receives the exact subject, accesses it,
returns a bound result, and the operator reconciles it without human relay.
Disposition: Proposed until authorized, implemented and verified.
```

This is grounded in the documented wiki retrospective but is not a substitute for the actual friction entry or its existing disposition.

### 10.12 Implementation recommendations and priorities

Use this as a proposed sequence, not a second roadmap. Existing authorized work and open PRs take precedence. Adopt a method only if it improves observable outcomes without weakening authority or increasing process burden.

| Priority | Existing owner | Proposed smallest useful intervention | Acceptance / evidence |
| --- | --- | --- | --- |
| 1 | PR #6, Helpers and Communication, existing task/review/handoff templates | Review the existing readiness/freshness repair before proposing anything additional. Exercise actual consequential dispatch and return, including inaccessible evidence and stale revision. | Receiver can access input; receipt comes from receiver; stale review cannot become current; correct result reconciled; bounded fallback; no unnecessary human relay. |
| 2 | AGI Standard, Request Compilation, task template | Improve a small sample of actual task contracts using STE/NASA wording and worked contrast examples, preserving existing fields and authority. | Fresh agents correctly identify output, boundary, verification and failure branch; no schema duplication or authority expansion; fewer material clarification errors. |
| 3 | CURRENT, roadmap/task status, operator views | Test concise BLUF/SBAR presentation for blocker, next action, decision and completion. Reuse existing state projection and interface. | Human identifies required action or absence of one accurately; no misleading status; less relay and avoidable interruption. |
| 4 | FIRST_RUN, wiki, playbook index, information lifecycle | Improve one onboarding or routine-retrieval path using Diátaxis, pre-training and minimal worked examples. | Fresh user finds correct owner, starts and completes bounded task, distinguishes transport from task truth, and does not need extra chat coaching. |
| 5 | Context Builder, Skill routing, information classes | Evaluate selective context and source-role labeling on existing frozen cases before changing retrieval. | Required authority/evidence not omitted; no unauthorized context promotion; improved success or lower cost at equivalent reliability. |
| 6 | Research, Tenth Seat, Emergence, Repair and Learning, evaluation | Improve evidence summaries and experiment reporting without adding a policy layer. | Competing claims and uncertainty are legible; countermeasure verified; meaningful findings retained; no increase in unsupported promotion or parent drift. |
| Conditional | hcom integration | Reconcile proposed UI/role communication with canonical TaskStore; test real delivery, recovery, and authority boundaries. | No task truth duplication, unauthorized claim/role transfer, missed result or misleading status. |

**Do not do:** global rewrite of every playbook, a new universal communication standard, mandatory message formatting for ordinary chat, blanket Teach-Back or additional operator approval loops, unvalidated cognitive-load claims for LLMs, strict STE enforcement throughout THINK, or an independent duplicate status store. In particular, do not modify AGENTS.md under generic documentation authority.

### 10.13 Measuring whether the changes work

The MAPSL master objective is reliable, autonomous work with minimal necessary intervention. Communication quality should therefore be evaluated by observable behavior and cost, not a readability score or subjective preference alone.

| Evaluation dimension | Proposed measure | Test or control |
| --- | --- | --- |
| Comprehension | Correct goal, inputs, authority boundary, non-goals and proof | Fresh-agent task reconstruction and execution, without original chat or hidden coaching. |
| Actionability | Correct next action and handling of conditional branches | Matched scenario with a missing dependency or denied action; compare decisions and evidence. |
| Fidelity | Omitted requirements, weakened permissions, incorrect source status | Compare original contract and revised presentation field by field; adversarial paraphrase cases. |
| Dispatch reliability | Accessible-evidence rate, actual receipt rate, correct revision returns, unreconciled messages | Controlled live or disposable dispatch/return with unavailable recipient and stale revision fixtures. |
| Operator burden | Human relays, routine approval requests, repeated prompts, time spent determining next action | Compare comparable parent tasks; count required versus avoidable interventions. |
| Retrieval efficiency | Correct owner reached, documents/hops and tokens read | Fresh-agent navigation with routine and exceptional tasks; prioritize correctness over lower counts. |
| Review quality | Findings with reproducible proof, stale or ineligible reviews rejected, unsupported approvals | Independent review on known defect and clean cases with pinned subject. |
| Learning quality | Repeat incident rate, verified countermeasure, provenance and safe lesson selection | Replay frozen regression case and held-out variants. |
| End-to-end objective | Parent completion, time/cost, risk and scope adherence | Paired baseline vs revised method under matched model/provider, task, tools and budget where possible. |

Use existing simulation design and evaluation mechanisms first. Preserve baseline, revision, model/harness configuration, exact inputs, output evidence and limitations. For a meaningful experiment, avoid training on the held-out cases or changing multiple variables without recording them. No numerical improvement target is asserted here; establish baselines and agree on risk-appropriate thresholds before claiming adoption success. For medium/high-risk changes, follow MAPSL's independent review and actual verification requirements. Test destructive/external action denials in safe disposable fixtures, not against production systems.

### 10.14 Final assessment

MAPSL's strongest communication asset is its ability to preserve intent, authority and evidence across work. Its greatest opportunity is to make the transition between those pieces more reliable and less expensive. A concise, polished prompt is useful only if the receiving worker can access the right information, take the authorized action, prove the outcome and return it to the right owner.

The recommended approach is therefore a **communication lens applied to existing owners**:

- STE-inspired and NASA-style precision for action and verification.
- Closed-loop receipt and reconciliation for consequential coordination.
- Plain Language, BLUF and SBAR for humans and actionable state surfaces.
- Diátaxis, Information Mapping and progressive disclosure for knowledge routing.
- Grice, structured arguments and examples for reasoning, research and learning.
- Deterministic schemas and checks for canonical machine-facing facts.

The guide intentionally does not recommend wholesale adoption of any external framework. The methods are complementary, and the platform must remain able to select the smallest sufficient method for the actual work.

**Assessment disposition:** Notes only. No repository changes, merges, deployment, authority changes or new work authorization. The next useful implementation decision, if requested, would be to choose a narrow existing artifact or communication boundary for an evidence-based pilot rather than rewrite the platform.
