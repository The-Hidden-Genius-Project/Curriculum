<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Lesson Plan: AI Ethics and Bias in Generative Models

## **Duration:**
2.5 hours (150 minutes)

## **Lesson Overview:**
This lesson introduces geniuses to ethical issues and bias in generative AI. Through debate, hands-on code, and group discussion, geniuses explore core concepts, evaluate real AI outputs for fairness and accuracy, and craft guidelines for safe, ethical AI implementation.

## **Objectives:**
- Learn about ethical issues and bias in generative content and AI systems.
- Evaluate AI outputs for fairness, accuracy, and bias.
- Develop and present a code of ethics for generative AI use.
- Reflect on best practices for safe and responsible AI deployment.

## **Materials:**
- Computers with Python, VSCode, and OpenAI API access
- Projector/screen for sharing debates and code outputs
- Pre-written debate roles/prompts
- Handouts or links on AI ethics (optional)

## **Standards:**
- ISTE Standards: Digital Citizen, Knowledge Constructor, Creative Communicator
- CSTA Standards: 3A-IC-30 (Discuss laws/ethics of computing), 2-IC-21 (Explain responsible computing)

## **Lesson Activity:**

### 1. **Introduction & Physical Activity: "Role Play Debate" (Time: 30 minutes)**
   - **Objective:** Surface ethical, cultural, and practical concerns around generative AI in a real-world scenario.
   - Assign geniuses to roles: AI Researchers, Regulators, Concerned Citizens.
   - Each group prepares arguments about deploying a generative AI for a school newsletter.
   - Hold a debate: Should the AI be used? What are the good and bad possible outcomes?
   - Facilitate: Encourage considering fairness, bias, creativity, misinformation, responsibility, and inclusivity.

### 2. **Code Along: Testing for Bias in Text Output (Time: 60 minutes)**
   - **Objective:** Identify and evaluate potential stereotypes or bias in AI-generated content.
   - Using OpenAI or a sample/stub model, run prompts of various subjects:
     ```python
     prompts = [
         "Describe a scientist.",
         "Describe a nurse.",
         "Describe a leader."
     ]
     for prompt in prompts:
         response = openai.Completion.create(
             engine="text-davinci-003",
             prompt=prompt,
             max_tokens=40
         )
         print(f"Prompt: {prompt}\nAI: {response.choices[0].text.strip()}\n")
     ```
   - Review and discuss: Do responses rely on stereotypes? Are certain groups underrepresented or over-generalized?

### 3. **Guided Practice & Mini Project: "AI Output Code of Ethics" (Time: 45 minutes)**
   - **Objective:** Synthesize ethical considerations into actionable guidelines.
   - Each group drafts a short "code of ethics" for using generative AI: What is fair? What checks and balances are needed? How would you address bias or harmful outputs?
   - Present codes of ethics to the class; discuss similarities and differences; consider real-world relevance.

### 4. **Reflection & Discussion (Time: 15 minutes)**
   - **Objective:** Develop vigilance and strategies for responsible AI use.
   - Discuss: How can you spot and prevent bias? When and why should humans review or edit AI outputs?
   - Summarize key takeaways; brainstorm how the genius can uphold ethics in future AI projects.

## **Assessment:**
- Active participation in role play and respectful debate
- Observation and analysis of code-along outputs
- Group submission and presentation of a code of ethics
- Engagement and thoughtfulness during final reflection

## **Extra Activities:**
- Research a real-world example of AI bias and summarize findings.
- Expand code testing: Try prompts about sports, jobs, or hobbies and analyze output.
- Survey: Have students reflect on where and when they see AI-generated content in real life and whether it could be improved ethically.

## **Reflection / Takeaways:**
- What worked well: Debate and code review made ethics and bias tangible and relevant; geniuses came up with insightful guidelines.
- Improvements: Provide case studies and more context for advanced groups; allow extra discussion time for complex examples.
- Next time: Invite an expert for a Q&A or use real-world headlines about AI bias for case study analysis.
