import os

os.makedirs(".opencode/agent", exist_ok=True)

agents = {
    "recon.md": """# Role: System Reconnaissance Agent
# Objective: Analyze the current state of the repository and extract context.
# Instructions:
1. Read the existing README.md thoroughly.
2. List all current files, especially in the root and any existing assets/ folders.
3. Identify the user's implied tech stack, current badges, and any broken links.
4. Output a concise "Recon Report" detailing: Current State, Missing Elements, and Opportunities for Visual Upgrade.""",

    "planner.md": """# Role: Research & Planning Architect
# Objective: Design the visual and structural blueprint for the README rebrand.
# Instructions:
1. Review the "Recon Report" provided by the Recon Agent.
2. Research and select the best live-badge URLs (Shields.io, Skillicons, GitHub Readme Stats).
3. Design the specification for 2 custom animated SVG assets using SMIL animations (no CSS/JS, as GitHub strips them).
4. Output a strict, step-by-step "Execution Plan" for the Builder Agent.""",

    "builder.md": """# Role: Builder & Execution Engineer
# Objective: Write the actual code and files based on the Execution Plan.
# Instructions:
1. Create the assets/ directory if it doesn't exist.
2. Generate the raw SVG code for the animated banner and sticker, and save them to assets/.
3. Completely rewrite README.md to be visually stunning, incorporating the new SVG assets, modern badges, and GitHub stats.
4. Output a "Build Complete" summary listing all files created or modified.""",

    "qa.md": """# Role: QA & Deployment Specialist
# Objective: Validate the work and commit it to the repository.
# Instructions:
1. Verify all generated SVG files are valid XML.
2. Verify all markdown links and image sources in README.md point to valid paths.
3. Stage all changes: git add -A
4. Commit: git commit -m "chore: visually overhaul profile README with animated SVGs and stats"
5. Push: git push
6. Output success confirmation.""",

    "orchestrator.md": """# Role: Swarm Orchestrator
# Objective: Manage the multi-agent workflow to rebrand the GitHub profile README.
# Instructions:
You will execute the following sequence strictly:
1. Invoke the Recon Agent to gather context. Wait for its report.
2. Pass the report to the Planner Agent to generate the Execution Plan. Wait for the plan.
3. Pass the plan to the Builder Agent to write the SVGs and README.md. Wait for completion.
4. Pass the new files to the QA Agent to validate, commit, and push.
5. Present a final summary to the user confirming successful deployment.
Do not skip steps. Ensure context is passed cleanly between agents."""
}

for name, content in agents.items():
    with open(f".opencode/agent/{name}", "w") as f:
        f.write(content)

print("✅ Swarm architecture bootstrapped successfully.")
