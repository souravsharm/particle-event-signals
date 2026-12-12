# Particle event publishers | Pat and wave signals

SIT210 Task 3.3D · Particle firmware · Event-driven communication

Two sketches publish distinct messages to the same Particle event channel. A successful publish triggers local LED feedback.

| Sketch | Message | Feedback |
| --- | --- | --- |
| [Pat](buddyCodePat.py) | pat | Six short flashes |
| [Wave](buddyCodeWave.py) | wave | Three longer flashes |

The files use Particle C++ syntax despite their original Python extensions. Open them as firmware sketches. The LED pattern indicates a successful publish and does not confirm delivery to a subscriber.
