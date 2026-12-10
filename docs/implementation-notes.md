# Implementation Notes

## 1. Repeated Jump Triggering

### Problem
    Holding a closed fist continuously caused SPACE to be triggered on every frame, resulting in repeated and unwanted jump commands.

### Investigation
    Explored two approaches:

    - Edge-triggered detection: Trigger a jump only when a closed fist is first detected. This prevents repetition but requires opening and closing the fist for every jump.

    - Time-based triggering: Allow another jump after a predefined interval while the fist remains closed.

### Decision
    Implemented a time-based repeat mechanism.

### Implementation
    JUMP_INTERVAL = 0.583

### Reasoning
    The interval was experimentally successful and 
    approximately matched the Dino's jump cycle.

### Limitations
    The interval is not a guaranteed landing-time measurement.

---

