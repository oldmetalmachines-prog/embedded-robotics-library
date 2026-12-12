# Third-Party Notices

This repository includes or references third-party projects. Each project retains its own license.

If a third-party project is included as a vendored copy (present in this repo as a directory), its LICENSE file
must remain intact in that directory. When possible, prefer using upstream links or git submodules instead of
vendoring full repositories.

## Git submodules (pinned commits, not vendored copies)

- awesome-embedded-rust — https://github.com/rust-embedded/awesome-embedded-rust
- awesome-esp-rust — https://github.com/esp-rs/awesome-esp-rust
- rppal — https://github.com/golemparts/rppal

## Notes

If you remove a vendored directory in favor of a submodule or external link, update this file accordingly.

## Industrial Protocol Crates (referenced/adapted code)

- ethercrab — https://github.com/ethercrab-rs/ethercrab — Author: James Waples — License: MIT/Apache-2.0
- etherage — https://github.com/jimy-byerley/etherage — License: LGPL-3.0
- tokio-modbus — https://github.com/slowtec/tokio-modbus — License: MIT/Apache-2.0
- socketcan — https://github.com/socketcan-rs/socketcan-rs — License: MIT/Apache-2.0
- embedded-can — https://github.com/rust-embedded/embedded-hal — License: MIT/Apache-2.0

## Hobby Motor Driver Crates (referenced/adapted code)

- uln2003 — https://github.com/Obirvalger/uln2003 — License: MIT
- stepper — https://github.com/flott-motion/stepper — License: MIT/Apache-2.0
- tb6612fng — https://github.com/jacobrosenthal/tb6612fng-rs — License: MIT
- tmc2209_pi — https://github.com/andrewseidl/tmc2209_pi — License: MIT
- esp-drv8833 — https://github.com/nguterresn/esp-drv8833 — License: MIT

## J1939 / Automotive CAN (referenced/adapted code)

- Open-SAE-J1939 — https://github.com/DanielMartensson/Open-SAE-J1939 — Author: Daniel Mårtensson — License: MIT
- J1939-Framework — https://github.com/famez/J1939-Framework — Author: famez — License: MIT
- python-can-j1939 — https://github.com/juergenH87/python-can-j1939 — Author: juergenH87 — License: MIT

## Yaskawa / Industrial Servo (referenced/adapted code)

- IGH-EtherCAT-motor-control-sample — https://github.com/CalvinHsu1223/IGH-EtherCAT-motor-control-sample — Author: CalvinHsu1223 — License: GPL-2.0 (IgH EtherCAT Master header in servo-control/yaskawa-ethercat/c/)

---

## OBD9141
- **Location:** obd2-diagnostics/cpp/obd9141/
- **Source:** https://github.com/iwanders/OBD9141
- **Author:** Ivor Wanders
- **License:** MIT
- **Purpose:** ISO 9141-2 and ISO 14230 (KWP2000) K-Line OBD-II diagnostics for pre-CAN vehicles. Supports Arduino, ESP32, Teensy.

---

## jetson-gpio
- **Location:** jetson-ros2/gpio/python/jetson-gpio/
- **Source:** https://github.com/NVIDIA/jetson-gpio
- **Author:** NVIDIA Corporation; Ben Croston (RPi.GPIO lineage)
- **Copyright:** (c) 2012-2017 Ben Croston; (c) 2019 NVIDIA Corporation (see `LICENSE.txt`)
- **License:** MIT
- **Purpose:** Official NVIDIA Python library for Jetson GPIO control (Orin, AGX, Nano, Xavier)

---

## JetsonXavierGPIO
- **Location:** jetson-ros2/gpio/cpp/jetson-xavier-gpio/
- **Source:** https://github.com/gaosiy/JetsonXavierGPIO
- **Author:** gaosiy (2019), originally from MengHuanLee/jetsonTX2GPIO; based on JetsonHacks (2015) and RidgeRun (2011) code
- **License:** BSD-4-Clause (original 4-clause BSD with the RidgeRun advertising clause, per the `jetsonGPIO.h` header). **Not MIT.** Upstream has no LICENSE file and no GitHub licence; the header is the only licence grant. The advertising clause makes this code GPL-incompatible.
- **Purpose:** C/C++ sysfs GPIO interface for Jetson AGX Xavier

---

## isaac_ros_jetson
- **Location:** jetson-ros2/isaac-ros/isaac_ros_jetson/
- **Source:** https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_jetson
- **Author:** NVIDIA Corporation
- **License:** MIT (see `LICENSE.md`, Copyright (c) 2024 NVIDIA Corporation)
- **Purpose:** ROS2 Jetson stats, power monitoring, thermal management as diagnostic topics

---

## ros2_socketcan
- **Location:** jetson-ros2/can-bus/ros2_socketcan/
- **Source:** https://github.com/autowarefoundation/ros2_socketcan
- **Author:** Autoware Foundation
- **License:** Apache-2.0
- **Purpose:** ROS2 wrapper around Linux SocketCAN - bridges CAN bus to ROS2 topics

---

## ros2_canopen
- **Location:** jetson-ros2/can-bus/ros2_canopen/
- **Source:** https://github.com/ros-industrial/ros2_canopen
- **Author:** ROS-Industrial Consortium
- **License:** Apache-2.0
- **Purpose:** CANopen driver framework for ROS2 - servo drives over CAN

---

## rs-opw-kinematics
- **Location:** robotic-arms/rs-opw-kinematics/
- **Source:** https://github.com/bourumir-wyngs/rs-opw-kinematics
- **Author:** Bourumir Wyngs
- **License:** BSD-3-Clause
- **Purpose:** Analytical inverse/forward kinematics for 6-axis OPW industrial robots (Rust)

---

## DynamixelSDK
- **Location:** robotic-arms/DynamixelSDK/
- **Source:** https://github.com/ROBOTIS-GIT/DynamixelSDK
- **Author:** ROBOTIS Co., Ltd.
- **License:** Apache-2.0
- **Purpose:** Official SDK for Dynamixel servo motors (C, C++, Python, and more)

---

## pymycobot
- **Location:** robotic-arms/pymycobot/
- **Source:** https://github.com/elephantrobotics/pymycobot
- **Author:** Elephant Robotics
- **License:** MIT
- **Purpose:** Python serial API for MyCobot and MechArm robotic arms

---

## openrr
- **Location:** robotic-arms/openrr/
- **Source:** https://github.com/openrr/openrr
- **Author:** OpenRR Contributors
- **License:** Apache-2.0
- **Purpose:** Open Robot Rust framework — kinematics, path planning, collision avoidance

---

## interbotix_ros_manipulators
- **Location:** robotic-arms/interbotix_ros_manipulators/
- **Source:** https://github.com/Interbotix/interbotix_ros_manipulators
- **Author:** Trossen Robotics (Interbotix)
- **License:** BSD-3-Clause (see `LICENSE`, Copyright (c) 2023 Trossen Robotics)
- **Purpose:** ROS2 packages for Interbotix robot arms (WidowX, ReactorX series)

---

## moveo_ros
- **Location:** robotic-arms/moveo_ros/
- **Source:** https://github.com/jesseweisberg/moveo_ros
- **Author:** Jesse Weisberg
- **License:** MIT (see `LICENSE`, Copyright (c) 2018 Jesse Weisberg)
- **Purpose:** ROS1 packages for the Moveo open-source 3D-printed robotic arm

---

## pyobd / python-OBD
- **Location:** obd2-diagnostics/python/
- **Source:** https://github.com/barracuda-fsh/pyobd (bundles python-OBD, https://github.com/brendan-w/python-OBD, in `obd/`)
- **Author:** Jure Poljsak (barracuda-fsh); python-OBD by Brendan Whitfield; derived from pyOBD by Donour Sizemore, Secons Ltd. and Peter J. Creath
- **License:** GPL-2.0-or-later (per the file headers: "either version 2 of the License, or (at your option) any later version"). **This directory is not MIT.**
- **Purpose:** OBD-II diagnostics over ELM327 adapters (live sensors, DTCs, vehicle info)

---

## AgIsoStack++
- **Location:** farm-equipment/isobus/cpp/
- **Source:** https://github.com/Open-Agriculture/AgIsoStack-plus-plus
- **Author:** Open-Agriculture contributors
- **License:** MIT
- **Purpose:** ISOBUS (ISO 11783) and J1939 CAN stack for agricultural equipment (C++)
