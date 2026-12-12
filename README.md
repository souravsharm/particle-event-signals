# Particle event publishers | Pat and wave signals

Particle firmware · Event-driven communication

Two sketches publish distinct messages to the same Particle event channel. A successful publish triggers local LED feedback.

| Sketch | Message | Feedback |
| --- | --- | --- |
| [Pat](buddyCodePat.py) | pat | Six short flashes |
| [Wave](buddyCodeWave.py) | wave | Three longer flashes |

The files use Particle C++ syntax despite their original Python extensions. Open them as firmware sketches. The LED pattern indicates a successful publish and does not confirm delivery to a subscriber.

## Event configuration

Both sketches publish to `buddy-signal` by default. Set `SIGNAL_EVENT_NAME` to match your subscriber before building if you use an existing channel.
