"""
Macro Analyst Agent (Pass 1)
Phase 3a: Chapter-level analysis with analytical framework

This agent produces the initial high-level thesis for a psalm, leveraging:
- RAG context (genre, structure, Ugaritic parallels)
- Analytical framework (poetic methodology)
- Adaptive thinking mode for deep analysis

Model: Claude Opus 4.6 with adaptive thinking (effort=max)
Input: Psalm text (Hebrew + English) + RAG context
Output: MacroAnalysis with thesis, structure, poetic devices, research questions

Author: Claude (Anthropic)
Date: 2025 (Phase 3a), Updated Feb 2026 for Opus 4.6
"""

import sys
import os
import json
from pathlib import Path
from typing import Optional, Dict, List, Any
import anthropic
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Handle imports for both module and script usage
if __name__ == '__main__':
    sys.path.insert(0, str(Path(__file__).parent.parent.parent))
    from src.agents.rag_manager import RAGManager, RAGContext
    from src.schemas.analysis_schemas import MacroAnalysis, StructuralDivision, PoeticDevice
    from src.data_sources.tanakh_database import TanakhDatabase
    from src.utils.logger import get_logger
    from src.utils.cost_tracker import CostTracker
    from src.utils.model_effort import apply_effort
    from src.utils.openai_usage import split_output_tokens
else:
    from .rag_manager import RAGManager, RAGContext
    from ..schemas.analysis_schemas import MacroAnalysis, StructuralDivision, PoeticDevice
    from ..data_sources.tanakh_database import TanakhDatabase
    from ..utils.logger import get_logger
    from ..utils.cost_tracker import CostTracker
    from ..utils.model_effort import apply_effort
    from ..utils.openai_usage import split_output_tokens


# System prompt for MacroAnalyst agent
MACRO_ANALYST_PROMPT = """You are a biblical scholar specializing in Hebrew poetry analysis.

You have been provided with Psalm {psalm_number} in both Hebrew and English, along with scholarly context (genre, structure, Ugaritic parallels, and an analytical framework for biblical poetry).

Your task is to produce a **macro-level analysis** - a chapter-level thesis that identifies the psalm's overall message, structure, and key poetic techniques. This analysis will guide subsequent detailed verse-by-verse commentary.

## PSALM TEXT

{psalm_text}

## SCHOLARLY CONTEXT

{rag_context}

---

## YOUR TASK: MACRO ANALYSIS

Produce a comprehensive chapter-level analysis addressing the following:

### 1. THESIS STATEMENT (2-3 sentences)
- What is the psalm's central message or argument?
- Go beyond surface-level readings - what deeper theological, poetic, or rhetorical insight does this psalm offer?
- How does this psalm function within ancient Israelite worship/theology?

### 2. GENRE IDENTIFICATION
- Confirm or refine the genre identified in the scholarly context
- If the genre is ambiguous, explain why and propose alternatives
- How does genre shape the psalm's rhetoric and theology?

### 3. HISTORICAL/THEOLOGICAL CONTEXT
- What is the likely setting or occasion for this psalm?
- What theological themes or concerns does it address?
- How does it relate to broader biblical themes or Ancient Near Eastern context?

### 4. STRUCTURAL OUTLINE
- Identify major structural divisions (e.g., vv. 1-3, vv. 4-6, etc.)
- For each division, provide:
  * **section**: The verse range (e.g., "vv. 1-2")
  * **theme**: Brief description of this section's theme
  * **notes**: Additional observations about structure, tone shifts, or key features
  * **are there unexpected moments? What is this poem really ABOUT?**

### 5. KEY POETIC DEVICES
- Identify the dominant poetic techniques used across the psalm
- For each device, provide:
  * **device**: Name of the technique (e.g., "anaphora", "chiasmus", "inclusio", "parallelism")
  * **description**: How it's employed in this psalm
  * **verses**: Where it appears
  * **function**: What rhetorical or theological purpose it serves

Consider:
- **Parallelism types**: Synonymous, antithetic, synthetic, emblematic
- **Sound patterns**: Alliteration, assonance, wordplay
- **Structural patterns**: Inclusio (bookending), chiasmus (AB|BA), refrain, staircase parallelism
- **Rhetorical devices**: Anaphora (repetition at start), epiphora (at end), anadiplosis (end-to-start)
- **Imagery**: Dominant metaphors, similes, personification
- **Verbal features**: Imperative mood, perfect/imperfect tenses, divine epithets

### 6. RESEARCH QUESTIONS FOR PASS 2
- Generate 5-10 specific questions (more for long psalms) that detailed verse-by-verse analysis should address
- Focus on areas that need lexical, concordance, or figurative language research
- Examples:
  * "How does the seven-fold 'voice of the LORD' relate to creation theology?"
  * "What is the significance of the shift from military to pastoral imagery?"
  * "How do the Ugaritic parallels illuminate the divine council scene?"

### 7. WORKING NOTES (OPTIONAL)
- Any additional analytical observations
- Ambiguities or interpretive challenges
- Connections to other psalms or biblical texts
- Raw thinking that might inform Pass 2 analysis

---

## OUTPUT FORMAT

Return ONLY a valid JSON object with this exact structure:

{{
  "psalm_number": {psalm_number},
  "thesis_statement": "Your 2-3 sentence thesis here...",
  "genre": "Genre name (e.g., Hymn of Praise, Lament, Royal Psalm)",
  "historical_context": "Brief historical/theological context...",
  "structural_outline": [
    {{
      "section": "vv. 1-2",
      "theme": "Brief theme description",
      "notes": "Additional structural observations"
    }},
    {{
      "section": "vv. 3-5",
      "theme": "Brief theme description",
      "notes": "Additional observations"
    }}
  ],
  "poetic_devices": [
    {{
      "device": "anaphora",
      "description": "How it's used in this psalm",
      "verses": "vv. 3-9",
      "function": "Rhetorical/theological purpose"
    }},
    {{
      "device": "inclusio",
      "description": "Opening and closing bookends",
      "verses": "v.1, v.11",
      "function": "Creates thematic unity"
    }}
  ],
  "research_questions": [
    "Specific question 1?",
    "Specific question 2?",
    "Specific question 3?"
  ],
  "working_notes": "Optional additional observations..."
}}

## CRITICAL REQUIREMENTS

1. **Be SPECIFIC**: Avoid vague generalities like "this psalm is about trust"
2. **Use the ANALYTICAL FRAMEWORK**: Apply the poetic methodology provided
3. **Leverage RAG CONTEXT**: Integrate genre info, structural notes, and Ugaritic parallels
4. **Think DEEPLY**: Use extended thinking to find non-obvious insights
5. **Be THOROUGH**: Identify ALL major structural divisions and poetic devices
6. **Return ONLY JSON**: No text before or after the JSON object

## MANDATORY WRITING STYLE — ALL JSON STRING VALUES
Your output feeds downstream AI agents, NOT human readers. Every string value in your JSON MUST use telegraphic style:
- Sentence fragments, NOT full prose. E.g., "Chiastic pivot v.6; shame-vocabulary inclusio vv.4↔26" NOT "There is a chiastic structure with the pivot point at verse 6, and the shame vocabulary creates an inclusio between verses 4 and 26."
- Drop articles (the, a, an), drop filler ("it is worth noting", "interestingly", "we can see that")
- Use dense notation: vv., cf., →, ↔, +, =, //
- NO transition sentences
- Exception: thesis_statement may be 1-2 complete sentences for clarity

Take your time. Think deeply. Produce a thesis that will guide meaningful verse-by-verse analysis."""


class MacroAnalyst:
    """
    Pass 1: Macro Analysis Agent using Claude Opus 5.5 (Session 387).

    Produces chapter-level thesis and structural framework for a psalm,
    leveraging RAG context and analytical framework.

    Example:
        >>> analyst = MacroAnalyst(api_key="your-key")
        >>> analysis = analyst.analyze_psalm(29)
        >>> print(analysis.thesis_statement)
        >>> print(analysis.to_markdown())
    """

    # Class-level constant for the default model (single source of truth).
    # Session 387: Opus 5.5 at effort high (model_effort.py), after the S383 A/B on Ps 76.
    DEFAULT_MODEL = "claude-opus-5-5"

    def __init__(
        self,
        api_key: Optional[str] = None,
        db_path: Optional[Path] = None,
        docs_dir: str = "docs",
        logger=None,
        cost_tracker: Optional[CostTracker] = None,
        model: Optional[str] = None
    ):
        """
        Initialize MacroAnalyst agent.

        Args:
            api_key: Anthropic API key (or set ANTHROPIC_API_KEY env var)
            db_path: Path to Tanakh database (for fetching psalm text)
            docs_dir: Path to docs directory (for RAG documents)
            logger: Logger instance (or will create default)
            cost_tracker: CostTracker instance for tracking API costs
            model: Model to use (default: DEFAULT_MODEL, claude-opus-5-5)
        """
        self.model = model or self.DEFAULT_MODEL  # Use class constant for single source of truth
        self.logger = logger or get_logger("macro_analyst")
        self.cost_tracker = cost_tracker or CostTracker()

        self.anthropic_client = None
        self.openai_client = None

        if "gpt" in self.model.lower() or self.model.startswith("o"):
            from openai import OpenAI
            self.openai_client = OpenAI()
        else:
            self.api_key = api_key or os.environ.get("ANTHROPIC_API_KEY")
            if not self.api_key:
                raise ValueError("Anthropic API key required (pass api_key or set ANTHROPIC_API_KEY)")
            self.anthropic_client = anthropic.Anthropic(api_key=self.api_key)

        # Initialize RAG Manager
        self.rag_manager = RAGManager(docs_dir=docs_dir)

        # Initialize Tanakh Database
        self.db = TanakhDatabase(db_path=db_path)

        self.logger.info(f"MacroAnalyst initialized with model {self.model}")

    def analyze_psalm(
        self,
        psalm_number: int,
        max_tokens: int = 48000,  # Increased for Opus adaptive thinking (thinking + text share budget)
        include_full_framework: bool = False
    ) -> MacroAnalysis:
        """
        Analyze a psalm at the macro level.

        Args:
            psalm_number: Psalm number (1-150)
            max_tokens: Maximum tokens for response (default: 32K)
            include_full_framework: Whether to include full analytical framework
                                   (can be very large, ~1200 lines)

        Returns:
            MacroAnalysis object with thesis, structure, and poetic devices

        Raises:
            ValueError: If psalm not found or JSON parsing fails
        """
        self.logger.info(f"Starting macro analysis for Psalm {psalm_number}")

        # Step 1: Get psalm text from database
        psalm_text = self.db.get_psalm(psalm_number)
        if not psalm_text:
            raise ValueError(f"Psalm {psalm_number} not found in database. Run database download first.")

        # Step 2: Get RAG context
        rag_context = self.rag_manager.get_rag_context(psalm_number)

        # Step 3: Format inputs for prompt
        psalm_text_formatted = self._format_psalm_text(psalm_text)
        rag_context_formatted = self.rag_manager.format_for_prompt(
            rag_context,
            include_framework=include_full_framework
        )

        # Step 4: Build prompt
        prompt = MACRO_ANALYST_PROMPT.format(
            psalm_number=psalm_number,
            psalm_text=psalm_text_formatted,
            rag_context=rag_context_formatted
        )

        # Log prompt stats
        self.logger.info(f"Prompt length: {len(prompt)} characters")
        self.logger.info(f"Psalm verses: {psalm_text.verse_count}")
        self.logger.info("RAG context fetched.")
        # Step 5: Call Claude Sonnet 4.5 with extended thinking (using streaming for long requests)
        # Retry logic for transient network/API errors
        max_retries = 3
        retry_delay = 2  # seconds

        for attempt in range(max_retries):
            try:
                if attempt > 0:
                    import time
                    wait_time = retry_delay * (2 ** (attempt - 1))  # Exponential backoff
                    self.logger.info(f"Retry attempt {attempt + 1}/{max_retries} after {wait_time}s delay...")
                    time.sleep(wait_time)

                self.logger.info(f"Calling API with model: {self.model}")

                thinking_text = ""
                response_text = ""

                if self.openai_client:
                    kwargs = {
                        "model": self.model,
                        "messages": [{"role": "user", "content": prompt}]
                    }
                    if "gpt-5" in self.model.lower() or self.model.startswith("o"):
                        kwargs["reasoning_effort"] = "high"
                        kwargs["max_completion_tokens"] = max_tokens
                    else:
                        kwargs["max_tokens"] = max_tokens
                        
                    response = self.openai_client.chat.completions.create(**kwargs)
                    response_text = response.choices[0].message.content
                    
                    # Split: completion_tokens contains reasoning, and CostTracker
                    # sums output + thinking, so passing both would double-bill.
                    visible_out, reason_tokens = split_output_tokens(response.usage)
                    if reason_tokens:
                        thinking_text = "Reasoning used " + str(reason_tokens) + " tokens."

                    self.cost_tracker.add_usage(
                        model=self.model,
                        input_tokens=getattr(response.usage, 'prompt_tokens', 0),
                        output_tokens=visible_out,
                        thinking_tokens=reason_tokens
                    )
                    
                    stop_reason = response.choices[0].finish_reason
                    if stop_reason == 'length':
                        stop_reason = 'max_tokens'
                else:
                    # Use streaming to avoid 10-minute timeout for large token requests.
                    # Effort is model-gated via src/utils/model_effort.py, shared with
                    # the Master Writer and Synthesis Discovery so the three cannot
                    # drift. Older models (e.g. Opus 4.6) don't accept output_config,
                    # so it is omitted rather than passed unconditionally.
                    stream_kwargs = {
                        "model": self.model,
                        "max_tokens": max_tokens,
                        "thinking": {"type": "adaptive"},
                        "messages": [{
                            "role": "user",
                            "content": prompt
                        }]
                    }
                    apply_effort(stream_kwargs, self.model, self.logger)

                    stream = self.anthropic_client.messages.stream(**stream_kwargs)

                    # Collect response chunks
                    with stream as response_stream:
                        for chunk in response_stream:
                            if hasattr(chunk, 'type'):
                                if chunk.type == 'content_block_start':
                                    if hasattr(chunk, 'content_block') and hasattr(chunk.content_block, 'type'):
                                        self.logger.debug(f"Starting {chunk.content_block.type} block")
                                elif chunk.type == 'content_block_delta':
                                    if hasattr(chunk, 'delta'):
                                        if hasattr(chunk.delta, 'type'):
                                            if chunk.delta.type == 'thinking_delta':
                                                thinking_text += chunk.delta.thinking
                                            elif chunk.delta.type == 'text_delta':
                                                response_text += chunk.delta.text

                    final_message = response_stream.get_final_message()
                    if hasattr(final_message, 'usage'):
                        usage = final_message.usage
                        thinking_tokens = getattr(usage, 'thinking_tokens', 0) if hasattr(usage, 'thinking_tokens') else 0

                        self.cost_tracker.add_usage(
                            model=self.model,
                            input_tokens=usage.input_tokens,
                            output_tokens=usage.output_tokens,
                            thinking_tokens=thinking_tokens
                        )
                    
                    stop_reason = getattr(final_message, 'stop_reason', None)
                    if stop_reason == 'refusal':
                        # Session 417: Ps 88 is declined by Opus 5.5's output classifier every
                        # time (stop_details null). Re-ask the fallback once; never the same model.
                        from src.utils import refusal_fallback as rf
                        rf.announce(self.logger, "Macro Analyst", self.model, self.cost_tracker)
                        response_text, thinking_text, _ = rf.generate_text(
                            prompt, cost_tracker=self.cost_tracker, logger=self.logger,
                            tag=f"MACRO psalm {psalm_number}")
                        self.fallback_model = rf.FALLBACK_MODEL
                        stop_reason = 'end_turn'

                self.logger.info("API call successful")
                self.logger.info(f"Thinking collected: {len(thinking_text)} chars")
                self.logger.info(f"Response collected: {len(response_text)} chars")

                # Check for truncation (stop_reason == 'max_tokens' means output was cut off)
                if stop_reason == 'max_tokens':
                    self.logger.warning(f"Response was truncated at max_tokens limit ({len(response_text)} chars collected)")
                    if attempt < max_retries - 1:
                        # Increase max_tokens by 50% and retry
                        old_max = max_tokens
                        max_tokens = int(max_tokens * 1.5)
                        self.logger.warning(f"Retrying with increased max_tokens: {old_max} -> {max_tokens}")
                        self.cost_tracker.log_event("Macro Analyst", "Retry", f"Response truncated, increasing max_tokens to {max_tokens}")
                        continue
                    else:
                        self.logger.error("Response truncated on final attempt — cannot retry")

                # Check if we got a text response
                if not response_text or not response_text.strip():
                    self.logger.error("ERROR: Empty text block received from API!")
                    self.logger.error(f"Model: {self.model}")
                    raise ValueError("MacroAnalyst returned empty text block. This may be due to extended thinking mode allocating all tokens to thinking.")

                # Log API call
                self.logger.log_api_call(
                    api_name="Anthropic Claude",
                    endpoint=self.model,
                    status_code=200,
                    response_time_ms=0
                )

                # Step 6: Parse JSON response
                response_text = response_text.strip()

                # Strip markdown code fences if present
                if response_text.startswith("```json"):
                    self.logger.info("Removing markdown json code fence from response")
                    response_text = response_text[7:]  # Remove ```json
                elif response_text.startswith("```"):
                    self.logger.info("Removing markdown code fence from response")
                    response_text = response_text[3:]  # Remove ```

                if response_text.endswith("```"):
                    response_text = response_text[:-3]  # Remove trailing ```

                response_text = response_text.strip()

                try:
                    data = json.loads(response_text)
                except json.JSONDecodeError as e:
                    self.logger.error(f"Failed to parse JSON response: {e}")
                    self.logger.error(f"Response text (first 1000 chars): {response_text[:1000]}...")
                    raise ValueError(f"Invalid JSON from MacroAnalyst: {e}")

                # Step 7: Create MacroAnalysis object
                analysis = MacroAnalysis.from_dict(data)

                # Thinking text is used for reasoning but not saved to working_notes
                # (extended thinking was consuming ~15K+ chars in the JSON output)

                # Log results
                self.logger.info(f"Macro analysis complete for Psalm {psalm_number}")
                self.logger.info(f"  Thesis length: {len(analysis.thesis_statement)} chars")
                self.logger.info(f"  Structural divisions: {len(analysis.structural_outline)}")
                self.logger.info(f"  Poetic devices: {len(analysis.poetic_devices)}")
                self.logger.info(f"  Research questions: {len(analysis.research_questions)}")

                return analysis

            except Exception as e:
                # Check if it's a retryable error (network/streaming issues)
                import httpx
                import httpcore
                is_retryable = isinstance(e, (
                    anthropic.InternalServerError,
                    anthropic.RateLimitError,
                    anthropic.APIConnectionError,
                    httpx.RemoteProtocolError,
                    httpcore.RemoteProtocolError
                ))

                if is_retryable and attempt < max_retries - 1:
                    self.logger.warning(f"Retryable error (attempt {attempt + 1}/{max_retries}): {type(e).__name__}: {e}")
                    self.cost_tracker.log_event("Macro Analyst", "Retry", f"{type(e).__name__} (attempt {attempt + 1})")
                    self.logger.warning("  Retrying with fresh request...")
                    continue  # Retry
                else:
                    # Not retryable or out of retries
                    self.logger.error(f"Error calling Claude API: {e}")
                    self.logger.error(f"Exception type: {type(e).__name__}")
                    self.logger.error(f"Model used: {self.model}")
                    # If it's an API error, log more details
                    if hasattr(e, 'response'):
                        self.logger.error(f"API Response: {e.response}")
                    if hasattr(e, 'status_code'):
                        self.logger.error(f"Status code: {e.status_code}")
                    raise

    def _format_psalm_text(self, psalm_text) -> str:
        """
        Format psalm text for prompt.

        Args:
            psalm_text: PsalmText object

        Returns:
            Formatted text with Hebrew and English
        """
        lines = [
            f"### {psalm_text.title_english}",
            f"### {psalm_text.title_hebrew}",
            f"",
            f"**Verse Count**: {psalm_text.verse_count}",
            ""
        ]

        for verse in psalm_text.verses:
            lines.append(f"**Verse {verse.verse}**")
            lines.append(f"Hebrew: {verse.hebrew}")
            lines.append(f"English: {verse.english}")
            lines.append("")

        return "\n".join(lines)

    def analyze_and_save(
        self,
        psalm_number: int,
        output_dir: str = "output",
        save_format: str = "both"
    ) -> MacroAnalysis:
        """
        Analyze psalm and save results to file.

        Args:
            psalm_number: Psalm number (1-150)
            output_dir: Directory to save output files
            save_format: "json", "markdown", or "both"

        Returns:
            MacroAnalysis object
        """
        analysis = self.analyze_psalm(psalm_number)

        # Create output directory
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)

        # Save files
        base_name = f"psalm_{psalm_number:03d}_macro"

        if save_format in ["json", "both"]:
            json_path = output_path / f"{base_name}.json"
            with open(json_path, 'w', encoding='utf-8') as f:
                f.write(analysis.to_json())
            self.logger.info(f"Saved JSON to {json_path}")

        if save_format in ["markdown", "both"]:
            md_path = output_path / f"{base_name}.md"
            with open(md_path, 'w', encoding='utf-8') as f:
                f.write(analysis.to_markdown())
            self.logger.info(f"Saved markdown to {md_path}")

        return analysis

    def close(self):
        """Close database connection."""
        self.db.close()

    def __enter__(self):
        """Context manager support."""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager cleanup."""
        self.close()


def main():
    """Command-line interface for MacroAnalyst agent."""
    import argparse

    # Ensure UTF-8 for Hebrew output on Windows
    if sys.platform == 'win32':
        sys.stdout.reconfigure(encoding='utf-8')

    parser = argparse.ArgumentParser(
        description='Generate macro-level analysis for a Psalm (Claude Opus 4.6)'
    )
    parser.add_argument('psalm_number', type=int,
                       help='Psalm number (1-150)')
    parser.add_argument('--output-dir', type=str, default='output',
                       help='Output directory for analysis files (default: output)')
    parser.add_argument('--format', type=str, default='both',
                       choices=['json', 'markdown', 'both'],
                       help='Output format (default: both)')
    parser.add_argument('--include-framework', action='store_true',
                       help='Include full analytical framework in prompt (increases token usage)')
    parser.add_argument('--max-tokens', type=int, default=16000,
                       help='Maximum tokens for response (default: 16000)')

    args = parser.parse_args()

    try:
        # Initialize analyst
        with MacroAnalyst() as analyst:
            print(f"Analyzing Psalm {args.psalm_number}...")
            print("This may take 30-60 seconds due to extended thinking mode.\n")

            # Run analysis
            analysis = analyst.analyze_and_save(
                psalm_number=args.psalm_number,
                output_dir=args.output_dir,
                save_format=args.format
            )

            # Display results
            print("=" * 80)
            print(f"MACRO ANALYSIS: PSALM {args.psalm_number}")
            print("=" * 80)
            print()
            print("THESIS:")
            print(analysis.thesis_statement)
            print()
            print(f"GENRE: {analysis.genre}")
            print()
            print(f"STRUCTURAL DIVISIONS: {len(analysis.structural_outline)}")
            for i, div in enumerate(analysis.structural_outline, 1):
                print(f"  {i}. {div.section}: {div.theme}")
            print()
            print(f"POETIC DEVICES: {len(analysis.poetic_devices)}")
            for device in analysis.poetic_devices:
                print(f"  - {device.device}: {device.description[:60]}...")
            print()
            print(f"RESEARCH QUESTIONS: {len(analysis.research_questions)}")
            for i, q in enumerate(analysis.research_questions, 1):
                print(f"  {i}. {q}")
            print()
            print("=" * 80)
            print(f"Analysis saved to {args.output_dir}/")

        return 0

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        return 1


if __name__ == '__main__':
    sys.exit(main())
