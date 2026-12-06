"""Agenda content for each day, rendered by make_agendas.py into one program agenda page per day.

Each row is (start, end, kind, title, bullets, activity). ``kind`` is talk | lab | brk and also
colors that row's segment on the to-scale day strip, so the strip always matches the agenda.
"""

from typing import NamedTuple


class Row(NamedTuple):
    """One agenda row."""

    start: str
    end: str
    kind: str
    title: str
    bullets: list[str] = []
    activity: str = ""


class Session(NamedTuple):
    """A morning or afternoon session heading and its rows."""

    heading: str
    span: str
    rows: list[Row]


class Day(NamedTuple):
    """One day of the program."""

    label: str
    date: str
    short_date: str
    hours: str
    title: str
    tool: str
    desc: str
    lab_label: str
    sessions: list[Session]
    outcomes: list[str]
    prerequisite: str
    lab_total_label: str = "Keyboard time"
    """Label for the day strip's total of lab minutes; Day 3 is demos, so not keyboard time."""
    instructors: tuple[str, ...] = ("Alex Djalali", "Alex Rhodeen")
    """Who teaches the day, lecturer first; Day 3 (December 2, 2026) was taught by Alex Djalali alone."""


DAYS: dict[str, Day] = {
    "day1": Day(
        label="Day 1",
        date="Tuesday, October 20, 2026",
        short_date="Tue, Oct 20, 2026",
        hours="8:00 AM – 5:00 PM",
        title="Generative AI for Daily Work",
        tool="Microsoft 365 Copilot",
        desc=(
            "Practical, hands-on experience with AI tools for operational and administrative roles "
            "at Ft. Benning. Participants learn to work AI into daily workflows, including facilities "
            "maintenance, contracting, and business management, while keeping strictly to internal "
            "security and data privacy policy."
        ),
        lab_label="Hands-on lab",
        sessions=[
            Session(
                "Morning · Foundations &amp; Safe Use",
                "8:00 AM – 12:00 PM",
                [
                    Row(
                        "8:00",
                        "8:30",
                        "talk",
                        "AI Overview &amp; Context",
                        [
                            "A practical understanding of AI and where it fits in TIYA workflows"
                        ],
                    ),
                    Row(
                        "8:30",
                        "9:45",
                        "lab",
                        "Generative AI Fundamentals",
                        [
                            "Using tools like ChatGPT for writing, summarization, drafting, brainstorming, organizing ideas, analyzing information, and improving communication",
                            "A simple prompting structure",
                        ],
                        "Activity: Guided exercises",
                    ),
                    Row("9:45", "10:00", "brk", "Morning break"),
                    Row(
                        "10:00",
                        "10:45",
                        "talk",
                        "Responsible Use (TIYA Policy)",
                        [
                            "PII, PHI, CUI, and pricing restrictions",
                            "Data masking and safe input techniques",
                            "Human-in-the-loop practices for validation and oversight",
                        ],
                    ),
                    Row(
                        "10:45",
                        "12:00",
                        "lab",
                        "Role-Based Application Lab",
                        [
                            "Apply AI fundamentals directly to participants' own work and responsibilities"
                        ],
                        "Activity: Lab + share-outs",
                    ),
                    Row("12:00", "1:00", "brk", "Lunch"),
                ],
            ),
            Session(
                "Afternoon · Work Product &amp; Leadership Application",
                "1:00 PM – 5:00 PM",
                [
                    Row(
                        "1:00",
                        "1:15",
                        "talk",
                        "Afternoon Framing &amp; Recap",
                        [
                            "Key takeaways from the morning session",
                            "From tool usage to workflow and leadership application",
                        ],
                    ),
                    Row(
                        "1:15",
                        "2:45",
                        "lab",
                        "SOP Lifecycle Lab",
                        [
                            "Analyze and improve SOPs: generate, update, improve, and adapt procedures, flowcharts, communications, and training materials"
                        ],
                        "Activity: Scenario-based lab &amp; discussion",
                    ),
                    Row("2:45", "3:00", "brk", "Afternoon break"),
                    Row(
                        "3:00",
                        "4:30",
                        "lab",
                        "AI for Leadership Support &amp; Responsible AI Adoption",
                        [
                            "Using AI to support leadership thinking, communication, and interpersonal effectiveness",
                            "Applying AI to planning, reflection, decision-making, and team engagement",
                            "Enabling responsible adoption within teams: guiding usage, setting expectations, and reinforcing safe and effective practice",
                        ],
                        "Activity: Scenario-based lab &amp; discussion",
                    ),
                    Row(
                        "4:30",
                        "5:00",
                        "talk",
                        "Closing &amp; Assessment",
                        ["Reflection, application, and next steps"],
                    ),
                ],
            ),
        ],
        outcomes=[
            "Apply generative AI tools to day-to-day work tasks, including drafting, summarization, and organizing information.",
            "Use a simple prompting framework to improve the quality and usefulness of AI outputs.",
            "Practice responsible AI use, including data masking and human-in-the-loop validation, in line with TIYA policy.",
            "Apply AI to real workflows to generate, update, and improve operational materials and processes.",
            "Use AI to support leadership activities, including planning, communication, reflection, and decision-making.",
        ],
        prerequisite="None.",
    ),
    "day2": Day(
        label="Day 2",
        date="Wednesday, October 21, 2026",
        short_date="Wed, Oct 21, 2026",
        hours="8:30 AM – 4:30 PM",
        title="Agentic AI with Microsoft Copilot",
        tool="Copilot agent builder",
        desc=(
            "Building practical, human-centered agentic AI capabilities with Microsoft Copilot. The "
            "workshop focuses on no-code and low-code approaches to creating AI agents. For participants "
            "who completed Day 1 in June 2026; the day opens with a short Day 1 review."
        ),
        lab_label="Hands-on build",
        sessions=[
            Session(
                "Morning",
                "8:30 AM – 12:15 PM",
                [
                    Row(
                        "8:30",
                        "10:15",
                        "talk",
                        "Agentic AI Foundations",
                        [
                            "Day 1 in review: Mask → Ask → Check",
                            "Introduction to AI agents",
                            "No-code ecosystems",
                            "The anatomy of an agent",
                        ],
                    ),
                    Row("10:15", "10:30", "brk", "Morning break"),
                    Row(
                        "10:30",
                        "12:15",
                        "lab",
                        "Building Real Agents",
                        ["Prompt engineering", "No-code agents", "Multi-tool agents"],
                        "Hands-on build",
                    ),
                    Row("12:15", "1:15", "brk", "Lunch"),
                ],
            ),
            Session(
                "Afternoon",
                "1:15 PM – 4:30 PM",
                [
                    Row(
                        "1:15",
                        "3:00",
                        "lab",
                        "Building Real Agents, Continued",
                        ["Event triggers", "Publishing agents"],
                        "Activity: Hands-on agent creation",
                    ),
                    Row("3:00", "3:15", "brk", "Afternoon break"),
                    Row(
                        "3:15",
                        "4:30",
                        "talk",
                        "Governance &amp; Security",
                        ["PII handling", "Risk assessment", "Model governance"],
                    ),
                ],
            ),
        ],
        outcomes=[
            "Understand the fundamentals of AI agent creation and common agent architectures.",
            "Design, configure, and deploy autonomous agents using no-code and low-code tools.",
            "Integrate reasoning, planning, tools, and memory into practical agent workflows.",
            "Apply security, privacy, safety, and trust principles when developing and deploying agentic AI.",
        ],
        prerequisite="Day 1, Generative AI for Daily Work.",
    ),
    "day3": Day(
        label="Day 3",
        date="Wednesday, December 2, 2026",
        short_date="Wed, Dec 2, 2026",
        instructors=("Alex Djalali",),
        hours="8:00 AM – 4:00 PM",
        title="Advanced Agents with Copilot Studio",
        tool="Microsoft Copilot Studio",
        desc=(
            "Agents that run without being asked. The instructor builds agents live in Microsoft Copilot Studio "
            "that start on an incoming email, run on a schedule, and hand work to other agents, then "
            "learn to operate them safely: untrusted input, monitoring, cost, and a documented off "
            "switch. Participants evaluate each build on paper (triage, briefing and routing logs, a "
            "red-team log, a runbook). Every build ends with a person reviewing the agent's output. The "
            "day opens with a short review of Day 2."
        ),
        lab_label="Live demo + exercise",
        sessions=[
            Session(
                "Morning · Always-On Agents",
                "8:00 AM – 12:00 PM",
                [
                    Row(
                        "8:00",
                        "8:30",
                        "talk",
                        "Welcome &amp; Day 2 in Review",
                        [
                            "How today works: the instructor builds, you evaluate",
                            "The autonomy ladder: from on-demand agents to triggered and autonomous agents",
                            "What changes when no one is watching: untrusted input, real actions, real cost",
                        ],
                    ),
                    Row(
                        "8:30",
                        "9:45",
                        "lab",
                        "From Agent Builder to Copilot Studio",
                        [
                            "A tour of Copilot Studio: knowledge, tools, agents, topics, triggers, and the activity view",
                            "Tools and connectors: how an agent acts in other systems",
                            "Build 1 (demo): the SOP Navigator, rebuilt, retested, and published for other agents to use",
                        ],
                        "Live demo + exercise",
                    ),
                    Row("9:45", "10:00", "brk", "Morning break"),
                    Row(
                        "10:00",
                        "12:00",
                        "lab",
                        "Event-Triggered Agents",
                        [
                            "Trigger, condition, payload, action, and human check",
                            "Agent instructions vs. payload instructions",
                            "Untrusted input: the email is data, not instructions",
                            "Build 2 (demo): a Work Order Intake agent that triages new request emails for a Facilities Lead",
                        ],
                        "Live demo + exercise",
                    ),
                    Row("12:00", "1:00", "brk", "Lunch"),
                ],
            ),
            Session(
                "Afternoon · Agent Teams &amp; Operations",
                "1:00 PM – 4:00 PM",
                [
                    Row(
                        "1:00",
                        "2:00",
                        "lab",
                        "Scheduled Agents",
                        [
                            "Scheduled prompts in Copilot Chat vs. recurrence triggers in Copilot Studio",
                            "Let the flow count; let the agent write",
                            "Build 3 (demo): a Monday Backlog Briefing posted to Teams for a lead to review",
                        ],
                        "Live demo + exercise",
                    ),
                    Row(
                        "2:00",
                        "2:45",
                        "lab",
                        "Multi-Agent Orchestration",
                        [
                            "Orchestrators and specialist agents",
                            "Child agents vs. connected agents, and when one agent is enough",
                            "Build 4 (demo): a Facilities Desk that routes questions to three specialist agents",
                        ],
                        "Live demo + exercise",
                    ),
                    Row("2:45", "3:00", "brk", "Afternoon break"),
                    Row(
                        "3:00",
                        "3:45",
                        "talk",
                        "Operating Autonomous Agents",
                        [
                            "Five new risks: injection, credentials, silent failure, cost, and chained errors",
                            "Red-teaming a triggered agent",
                            "Runbooks, risk tiers, and the off switch",
                        ],
                        "Activity: Red-team &amp; runbook",
                    ),
                    Row(
                        "3:45",
                        "4:00",
                        "talk",
                        "Closing &amp; Assessment",
                        [
                            "Knowledge check, the instructor's trigger shutdown, and next steps"
                        ],
                    ),
                ],
            ),
        ],
        outcomes=[
            "Decide whether an agent should run on demand, on an event, or on a schedule, and design its trigger, conditions, actions, and human check.",
            "Evaluate event-triggered and scheduled agents in Microsoft Copilot Studio that hand their output to a person for review, and say what to change.",
            "Design a multi-agent solution with an orchestrator and specialist agents, and judge when one agent is enough.",
            "Operate autonomous agents safely, including untrusted input, credentials, cost, monitoring, and a documented off switch.",
        ],
        prerequisite="Day 2, Agentic AI with Microsoft Copilot. No Copilot Studio license needed: the instructor demos every build.",
        lab_total_label="Demo + exercise time",
    ),
    "day4": Day(
        label="Day 4",
        date="[Date TBD]",
        short_date="[Date TBD]",
        hours="8:00 AM – 4:00 PM",
        title="Build Your Own Agent Team in Copilot Studio",
        tool="Microsoft Copilot Studio",
        desc=(
            "A capstone build day. Each participant designs and builds, from scratch, a triggered "
            "multi-agent solution for a workflow from their own job: an orchestrator and specialist "
            "agents in Microsoft Copilot Studio that start on an email or a schedule and act across "
            "several Microsoft 365 systems, with a person approving every consequential action. The "
            "build runs in four checkpoints, each ending with something that works, on sandbox data "
            "the participant makes, never real records. A partner red-teams it, and every trigger is "
            "turned off before the day ends. Every participant needs a Copilot Studio license."
        ),
        lab_label="Hands-on build",
        sessions=[
            Session(
                "Morning · Design &amp; Specialists",
                "8:00 AM – 12:00 PM",
                [
                    Row(
                        "8:00",
                        "8:30",
                        "talk",
                        "Welcome, Day 3 in Review &amp; the Build Brief",
                        [
                            "How today works: you build, the instructors coach, four checkpoints",
                            "The minimum spec: a trigger, an orchestrator, two specialists, three integrations, a human approval, an off switch",
                            "The reference pattern: Day 3's Work Order Intake and Facilities Desk, combined",
                        ],
                    ),
                    Row(
                        "8:30",
                        "9:30",
                        "lab",
                        "Checkpoint 1: Design Your Agent Team",
                        [
                            "Pick a workflow from your own job and fill in the agent card: trigger, orchestrator, specialists, integrations, human check",
                            "Make a sandbox: fictional documents and a small Excel table, with Mask → Ask → Check",
                            "Write your tests before you build; instructor sign-off on scope",
                        ],
                        "Activity: Agent card + sign-off",
                    ),
                    Row("9:30", "9:45", "brk", "Morning break"),
                    Row(
                        "9:45",
                        "12:00",
                        "lab",
                        "Checkpoint 2: Build the Specialists",
                        [
                            "Build each specialist agent with its own knowledge, instructions, and one tool",
                            "Descriptions drive routing: write them for the orchestrator, not for people",
                            "Test each specialist alone against your tests",
                        ],
                        "Hands-on build",
                    ),
                    Row("12:00", "1:00", "brk", "Lunch"),
                ],
            ),
            Session(
                "Afternoon · Orchestration, Triggers &amp; Operations",
                "1:00 PM – 4:00 PM",
                [
                    Row(
                        "1:00",
                        "1:45",
                        "lab",
                        "Checkpoint 3: The Orchestrator",
                        [
                            "Add the specialists as child or connected agents",
                            "Run your routing tests; fix descriptions, not prompts",
                        ],
                        "Hands-on build",
                    ),
                    Row(
                        "1:45",
                        "2:45",
                        "lab",
                        "Checkpoint 4: Trigger, Integrations &amp; Approval",
                        [
                            "Add the event or schedule trigger; the payload is data, not instructions",
                            "Act in at least three systems (for example Outlook, Teams, SharePoint, Excel, Planner)",
                            "Put an approval in front of every consequential action; fire the trigger end to end",
                        ],
                        "Hands-on build",
                    ),
                    Row("2:45", "3:00", "brk", "Afternoon break"),
                    Row(
                        "3:00",
                        "3:30",
                        "lab",
                        "Red-Team Swap &amp; Runbook",
                        [
                            "Your partner sends three attacks to your trigger; log and fix",
                            "Runbook: risk tier, owner, monitoring, cost, and the off switch",
                        ],
                        "Activity: Red-team &amp; runbook",
                    ),
                    Row(
                        "3:30",
                        "4:00",
                        "talk",
                        "Showcase, Shutdown &amp; Assessment",
                        [
                            "Table showcase: each agent fires end to end; three picked to show the room",
                            "Every trigger turned off, checked by a partner",
                            "Knowledge check, evaluation, and the path from sandbox to pilot",
                        ],
                    ),
                ],
            ),
        ],
        outcomes=[
            "Design a triggered multi-agent solution for a workflow from their own job, with a trigger, an orchestrator, specialist agents, integrations, and a human check, scoped to what can be built and tested in a day.",
            "Build and test it in Microsoft Copilot Studio: specialist agents with knowledge and tools, an orchestrator that routes by description, and an event or schedule trigger that acts in at least three connected systems.",
            "Put a human approval in front of every consequential action, and keep untrusted input out of the agent's instructions.",
            "Red-team, document, and switch off their own agent: an attack log, a runbook with a risk tier and owner, and a tested off switch.",
        ],
        prerequisite="Day 3, Advanced Agents with Copilot Studio. Every participant needs a Copilot Studio license and maker access to a training environment.",
    ),
}
