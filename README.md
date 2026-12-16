# lavis

## Linear Algebra Learning Assistant (AI Agent) for Physics BSc Students

This project is an AI-powered learning assistant that helps students with the whole topic of linear algebra.

## Overview & Goal

The goal of this project is to build a browser-accessible AI agent that supports students in learning linear algebra. It can interpret linear algebra expressions and, where it helps understanding, render them in an interactive 3D space where users can freely rotate, pan, and explore the mathematical concepts.

## Planned Features

- **Interactive 3D Visualizations:** Plot vectors, matrices, transformations, and linear expressions in a manipulable 3D environment.
- **Screenshot-to-Text (Vision):** Extract mathematical formulas and text directly from screenshots using a vision-language model (`qwen3-vl:8b`).
- **Template-Based Generation:** Utilize pre-written prompt and code templates to ensure reliable and accurate LLM outputs.
- **Cited Learning Resources:** Supplement results with references to online resources and specific textbook page numbers.

## Architecture & Implementation

- **Vision & Language Processing:** Powered by `qwen3-vl:8b` to handle multimodal inputs (text and screenshots).
- **Backend / API:** A dedicated server hosting the LLM to expose an API, making the agent accessible directly through a web browser.

## Getting Started

*(Add your installation and setup instructions here once the server and frontend are ready)*

```
# Clone the repository
git clone <your-repo-url>
cd <your-repo-folder>
```