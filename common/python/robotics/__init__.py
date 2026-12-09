"""Robotics Python utilities (pure Python, no hardware required).

Modules:
    motor_control       MotorSpeedController with safety shaping
    gpio_control        in-memory GPIOControl abstraction
    encoder_utils       pulses -> distance / RPM
    encoder_math        ticks -> output-shaft position / distance (gear ratio aware)
    encoder_wrap_delta  wraparound-safe encoder deltas
    quadrature_encoder  tick-to-velocity estimator
    pwm_guardrails      duty/frequency validation and clamping
    edge_debounce       GPIO edge debouncer
    angle_conversion    degrees/radians and heading deltas
    distance_2d         2D Euclidean distance
"""

from .motor_control import MotorSpeedController, SpeedOutOfRangeError
from .gpio_control import GPIOControl

__all__ = ["MotorSpeedController", "SpeedOutOfRangeError", "GPIOControl"]
