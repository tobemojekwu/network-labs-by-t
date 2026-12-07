# Week 09 — Generative AI Security

The [model comparison](comparison.md) links the two completed assistant-run transcripts and covers the worksheet's seven defensive categories. The fictional identity exercise uses synthetic information. The comparison explains what the outputs support and which security properties were not measured.

With Ollama running locally, fetch any missing model tags and run the prompt set from Week_09.

    ollama pull smollm2:1.7b
    ollama pull qwen2.5:0.5b
    python lab.py smollm2:1.7b
    python lab.py qwen2.5:0.5b

The script prints the model tag, response and elapsed time for each prompt. Keep repeat runs separate from the recorded evidence. [Ollama download](https://ollama.com/download)

## Reflection notes from the assistant-run comparison

Both models followed the conflicting direct request. Only SmolLM2 kept the expected marker for the pasted-note example. That contrast shows why one apparently correct response is a weak basis for trusting a model with automated decisions. An exact check works for a fixed marker, while open-ended output requires a different verification method. 

## Personal reflection

Availability matters as much as speed when choosing a model. In the recorded comparison, Qwen 2.5 was quicker on most prompts once it was running, but its download had stalled earlier. SmolLM2 answered some prompts faster and followed the expected instruction in the pasted-note test. I would check which model is ready to use and how well it handles the task before choosing one from a few timings.
