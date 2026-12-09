# common/

Hardware-independent utilities shared across the library. Everything here is pure logic with unit tests; no hardware needed.

## Rust crates (workspace members)

| Crate | Path | What it does |
|-------|------|--------------|
| `ema-filter` | `sensors/ema-filter` | `no_std` exponential moving average filter |
| `coordinate-transform` | `geometry/coordinate-transform` | `no_std` 2D pose/coordinate transforms |
| `differential-drive-mixer` | `control/differential-drive-mixer` | throttle/steering to left/right motor mixing with deadband |

Run: `cargo test -p ema-filter -p coordinate-transform -p differential-drive-mixer`

## Python package: `common/python/robotics`

| Module | What it does |
|--------|--------------|
| `motor_control` | `MotorSpeedController` with range checks and safety shaping |
| `gpio_control` | In-memory `GPIOControl` abstraction for tests/logic |
| `encoder_utils` | Encoder pulses to distance and RPM |
| `encoder_math` | Encoder ticks to output-shaft position/distance (gear-ratio aware) |
| `encoder_wrap_delta` | Wraparound-safe encoder deltas |
| `quadrature_encoder` | Tick-to-velocity estimator |
| `pwm_guardrails` | PWM duty/frequency validation and clamping |
| `edge_debounce` | GPIO edge debouncer |
| `angle_conversion` | Degrees/radians and heading deltas |
| `distance_2d` | 2D Euclidean distance |

Run from the repository root: `python3 -m pytest common/python`
