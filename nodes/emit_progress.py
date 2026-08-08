import time

from gen.messages_pb2 import ProbeInput, ProbeOutput
from gen.axiom_context import AxiomContext


def emit_progress(ax: AxiomContext, input: ProbeInput) -> ProbeOutput:
    """ADR-182 reference node: emits exactly three progress frames while the
    handler is still running, sleeping ``delay_ms`` between them so a
    subscriber can observe mid-execution arrival rather than a terminal
    flush. The payloads are deterministic — the e2e asserts them byte-level.

    ``ax.progress`` is a method on the concrete context impl (no-op under
    ``axiom dev`` and in unit tests, where the test double simply lacks it —
    hence the getattr guard, which is also what real packages should do while
    SDKs without the surface remain deployed).
    """
    progress = getattr(ax, "progress", None)
    delay = max(input.delay_ms, 0) / 1000.0
    for seq_payload in (
        ("step_started", {"step": "probe"}),
        ("text_delta", {"text": input.text}),
        ("step_completed", {"step": "probe"}),
    ):
        if progress is not None:
            progress(seq_payload[0], seq_payload[1])
        if delay:
            time.sleep(delay)
    return ProbeOutput(text=input.text.upper())
