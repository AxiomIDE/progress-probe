from gen.messages_pb2 import ProbeInput

from nodes.emit_progress import emit_progress


class _Recorder:
    def __init__(self):
        self.frames = []

    def progress(self, kind, data=None):
        self.frames.append((kind, data))

    class log:  # minimal logger double
        @staticmethod
        def info(msg, **attrs):
            pass


def test_emits_three_deterministic_frames_and_transforms():
    ax = _Recorder()
    out = emit_progress(ax, ProbeInput(text="hello", delay_ms=0))
    assert out.text == "HELLO"
    assert ax.frames == [
        ("step_started", {"step": "probe"}),
        ("text_delta", {"text": "hello"}),
        ("step_completed", {"step": "probe"}),
    ]


def test_tolerates_context_without_progress_surface():
    class _Bare:
        class log:
            @staticmethod
            def info(msg, **attrs):
                pass

    out = emit_progress(_Bare(), ProbeInput(text="x", delay_ms=0))
    assert out.text == "X"
