# Pylontech Battery Monitoring via WiFi
Forked from irekzielinski/Pylontech-Battery-Monitoring

This project allows you to control and monitor Pylontech US2000B, US2000C, US3000C, US5000, UP2500 batteries via console port over WiFi.
It it's a great starting point to integrate battery with your home automation.

**I take no responsibility for any damage that may occur. Use at your own risk.**

# Features:
  * Low cost (around 20$ in total).
  * Adds WiFi capability to your Pylontech US2000B/C , US3000C, US5000 battery.
  * Device exposes web interface that allows to:
    * send console commands and read response over WiFi (no PC needed)
    * battery information can be retrevied also in JSON format for easy parsing
  * MQTT support:
    * device pushes basic battery data like SOC, temperature, state, etc to selected MQTT server
  * Easy to modify code using Arduino IDE and flash new firmware over WiFi (no need to disconnect from the battery).
  * choose dhcp or static ip

See the project in action on [Youtube](https://youtu.be/7VyQjKU3MsU):</br>
<a href="http://www.youtube.com/watch?feature=player_embedded&v=7VyQjKU3MsU" target="_blank"><img src="http://img.youtube.com/vi/7VyQjKU3MsU/0.jpg" alt="See the project in action on YouTube" width="240" height="180" border="10" /></a>


# Hardware Requirements & Schematics

### Bill of Materials (BOM)
* **Microcontroller:** [Wemos D1 mini (ESP8266)](https://www.amazon.co.uk/Makerfire-NodeMcu-Development-ESP8266-Compatible/dp/B071S8MWTY/) or compatible ESP8266 board.
* **RS-232 Transceiver:** [SparkFun MAX3232 Breakout](https://www.sparkfun.com/products/11189) (or standard MAX3232 3.3V-compatible module).  
  > [!IMPORTANT]
  > Do **not** connect ESP8266 GPIOs directly to the Pylontech console port! Pylontech uses true RS-232 voltage levels (+/-12V) which will immediately destroy 3.3V microcontroller inputs without a MAX3232 level shifter.
* **Filter Capacitors:**  
  * **C1:** 10 uF (electrolytic or tantalum)  
  * **C2:** 0.1 uF / 100 nF (ceramic)  
  * *Recommended:* Place in parallel between 3.3V and GND to absorb ESP8266 Wi-Fi transmission power spikes and prevent brownout resets.
* **Console Cable:**
  * **US2000B:** 4-wire RJ10 connector cable (ensure all 4 wires/pins are present).
  * **US2000C / US3000C / US5000 / UP2500:** Standard RJ45 (8P8C) ethernet patch cable.

---

### Wiring Schematic

![Schematics](Schematics.png)

---

### Pinout Interconnection Table

| Signal Function | Wemos D1 Mini | MAX3232 Logic (TTL) | MAX3232 RS-232 | US2000B (RJ10) | US2000C / US3000C / US5000 (RJ45) | Wire Color (T-568B) | Notes |
|:---|:---|:---|:---|:---|:---|:---|:---|
| **Power (+3.3V)** | 3V3 | VCC | — | — | — | — | Regulated 3.3V DC (stabilized with C1 & C2) |
| **Ground (0V)** | G (GND) | GND | GND | **Pin 4** | **Pin 8** | Brown | Common 0V reference |
| **ESP TX -> Battery RX** | TX (GPIO1) | T1 IN | T1 OUT | **Pin 2** | **Pin 6** | Green | UART 115200 baud (Console In) |
| **Battery TX -> ESP RX** | RX (GPIO3) | R1 OUT | R1 IN | **Pin 3** | **Pin 3** | White-Green | UART 115200 baud (Console Out) |
| **Microcontroller 5V** | Micro-USB | — | — | — | — | — | Standard 5V USB power adapter (>= 1A) |

---

### Connector Pinout Reference

#### Option A: US2000B (RJ10 - 4P4C)
* **Pin 1:** Not Connected (N/C)
* **Pin 2:** Console RX <- MAX3232 T1 OUT
* **Pin 3:** Console TX -> MAX3232 R1 IN
* **Pin 4:** GND <-> System GND

#### Option B: US2000C / US3000C / US5000 / UP2500 (RJ45 - 8P8C)
* **Pins 1, 2, 4, 5, 7:** Not Connected (N/C)
* **Pin 3 (White-Green):** Console TX -> MAX3232 R1 IN
* **Pin 6 (Green):** Console RX <- MAX3232 T1 OUT
* **Pin 8 (Brown):** GND <-> System GND

![RJ45 Pinout](https://user-images.githubusercontent.com/19826327/146428324-29e3f9bf-6cc3-415c-9d60-fa5ee3d65613.png)


# How to get going:
  * Get Wemos D1 mini
  * Install arduino IDE and ESP8266 libraries as [described here](https://averagemaker.com/2018/03/wemos-d1-mini-setup.html)
  * Open [PylontechMonitoring.ino](PylontechMonitoring.ino) in arduino IDE
  * Make sure to copy content of [libraries subdirectory](libraries) to [libraries of your Arduino IDE](https://forum.arduino.cc/index.php?topic=88380.0).
  * Configure all parameters in file Pylontech.h for your use
    * Upload project to your device
  * Connect Wemos D1 mini to the MAX3232 transreceiver
  * Connect transreceiver to RJ10/RJ45 as descibed in the schematics (all three lines need to be connected)
  * Connect RJ10/RJ45 to the serial port of the Pylontech US2000 battery. If you have multiple batteries - connect to the master one.
  * Connect Wemos D1 to the power via USB
  * Find what IP address was assigned to your Wemos by your router and open it in the web-browser
  * You should be able now to connunicate with the battery via WiFi

# Pylontech Battery Monitor

This project uses an **ESP8266** to read data from a Pylontech battery (via Serial) and publish it to an MQTT broker.  
It also supports an internal web interface and (optionally) OTA updates.

---

## Configuration Parameters

All configuration values are located in [`Pylontech.h`](./Pylontech.h). Below is a description of each parameter you can customize according to your environment.

| Parameter                        | Description                                                                                                                                                                                                         | Example                               |
|----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|
| **`FW_VERSION`**                 | 1 for old Firmware, 2 for new firmware                                                                                                                                                                              | `#define const int FW_VERSION=1;`      |
| **`WIFI_SSID`**                  | The Wi-Fi network name (SSID) your ESP8266 should connect to.                                                                                                                                                      | `#define WIFI_SSID "MyWiFi"`          |
| **`WIFI_PASS`**                  | The password for your Wi-Fi network.                                                                                                                                                                               | `#define WIFI_PASS "MyPassword"`      |
| **`WIFI_HOSTNAME`**              | The hostname for your ESP8266. Useful for mDNS or other identification methods.                                                                                                                                    | `#define WIFI_HOSTNAME "MyBattery"`   |
| **`STATIC_IP`**                  | Uncomment to enable a static IP configuration (instead of DHCP).                                                                                                                                                   | `//#define STATIC_IP`                 |
| **`ip`**                         | The device’s static IP address (requires `#define STATIC_IP`).                                                                                                                                                     | `IPAddress ip(192, 168, 1, 50);`      |
| **`subnet`**                     | The subnet mask (requires `#define STATIC_IP`).                                                                                                                                                                    | `IPAddress subnet(255, 255, 255, 0);` |
| **`gateway`**                    | The default gateway for your network (requires `#define STATIC_IP`).                                                                                                                                              | `IPAddress gateway(192, 168, 1, 1);`  |
| **`dns`**                        | The DNS server (requires `#define STATIC_IP`).                                                                                                                                                                     | `IPAddress dns(192, 168, 1, 1);`      |
| **`AUTHENTICATION`**             | Uncomment to enable HTTP Basic Authentication for the internal web interface.                                                                                                                                      | `//#define AUTHENTICATION`            |
| **`www_username`**               | The username for HTTP Basic Authentication (only if `#define AUTHENTICATION`).                                                                                                                                     | `const char* www_username = "admin";` |
| **`www_password`**               | The password for HTTP Basic Authentication (only if `#define AUTHENTICATION`).                                                                                                                                     | `const char* www_password = "secret";`|
| **`ENABLE_MQTT`**                | Uncomment to enable MQTT functionality.                                                                                                                                                                            | `#define ENABLE_MQTT`                 |
| **`GMT`**                        | Set your time offset (in seconds) for NTP. Examples: **GMT+1** = 3600, **GMT+2** = 7200, **GMT-1** = -3600, etc.                                                                                                     | `#define GMT 7200`                    |
| **`MQTT_SERVER`**                | The hostname or IP address of your MQTT broker.                                                                                                                                                                    | `#define MQTT_SERVER "192.168.1.100"` |
| **`MQTT_PORT`**                  | The port your MQTT broker listens on.                                                                                                                                                                             | `#define MQTT_PORT 1883`              |
| **`MQTT_USER`**                  | The username for MQTT authentication (if required by the broker).                                                                                                                                                 | `#define MQTT_USER "mqttUser"`        |
| **`MQTT_PASSWORD`**              | The password for MQTT authentication (if required by the broker).                                                                                                                          
| **`HA_DISCOVERY_SENSOR_PREFIX`** | The Prefix for autodiscovery (homeassistant/sensor/).

## Home Assistant MQTT Discovery Sensors

When `ENABLE_MQTT` is defined and the firmware connects successfully to your MQTT broker, the following sensors will appear in Home Assistant via **MQTT Autodiscovery**.


---

### Global Sensors

These sensors describe the overall battery stack:

1. **SoC**  
   - **HA Name**: `Pylontech Battery SoC`  
   - **MQTT Topic**: `<MQTT_TOPIC_ROOT>soc`  
   - **Unit**: `%`  
   - **device_class**: `battery`  
   - **Description**: Total State of Charge (%) for the battery stack.

2. **temp**  
   - **HA Name**: `Pylontech Temperature`  
   - **MQTT Topic**: `<MQTT_TOPIC_ROOT>temp`  
   - **Unit**: `°C`  
   - **device_class**: `temperature`  
   - **Description**: Overall battery temperature (converted internally from millidegrees).

3. **currentDC**  
   - **HA Name**: `Pylontech Battery Current`  
   - **MQTT Topic**: `<MQTT_TOPIC_ROOT>currentDC`  
   - **Unit**: `mA`  
   - **device_class**: `current`  
   - **Description**: Summed DC current in milliamps (positive = charging, negative = discharging).

4. **powerDC**  
   - **HA Name**: `Pylontech DC Power`  
   - **MQTT Topic**: `<MQTT_TOPIC_ROOT>getPowerDC`  
   - **Unit**: `W`  
   - **device_class**: `power`  
   - **Description**: Approximate DC power in watts (calculated from voltage and current).

5. **powerIN**  
   - **HA Name**: `Pylontech Power IN`  
   - **MQTT Topic**: `<MQTT_TOPIC_ROOT>powerIN`  
   - **Unit**: `W`  
   - **device_class**: `power`  
   - **Description**: Instantaneous power (W) flowing into the battery (charging).

6. **powerOUT**  
   - **HA Name**: `Pylontech Power OUT`  
   - **MQTT Topic**: `<MQTT_TOPIC_ROOT>powerOUT`  
   - **Unit**: `W`  
   - **device_class**: `power`  
   - **Description**: Instantaneous power (W) flowing out of the battery (discharging).

---

### Per-Battery Sensors

Each physical battery is indexed by `ix` (0 to `MAX_PYLON_BATTERIES-1`). For each one, the firmware creates four additional sensors:

1. **Charging**  
   - **HA Name**: `Battery ix Charging`  
   - **MQTT Topic**: `<MQTT_TOPIC_ROOT><ix>/charging`  
   - **Unit**: *(none)* — returns `0` or `1`  
   - **Description**: Indicates whether this battery is charging (`1`) or not (`0`).

2. **Discharging**  
   - **HA Name**: `Battery ix Discharging`  
   - **MQTT Topic**: `<MQTT_TOPIC_ROOT><ix>/discharging`  
   - **Unit**: *(none)* — returns `0` or `1`  
   - **Description**: Indicates if the battery is discharging (`1`) or not (`0`).

3. **Idle**  
   - **HA Name**: `Battery ix Idle`  
   - **MQTT Topic**: `<MQTT_TOPIC_ROOT><ix>/idle`  
   - **Unit**: *(none)* — returns `0` or `1`  
   - **Description**: Indicates if this battery is in “Idle” state (`1`) or not (`0`).

4. **State**  
   - **HA Name**: `Battery ix State`  
   - **MQTT Topic**: `<MQTT_TOPIC_ROOT><ix>/state`  
   - **Unit**: *(none)*  
   - **Values**: `Idle`, `Charging`, `Discharging`, or `Unknown`  
   - **Description**: A textual status for the single battery.

Additionally, the firmware publishes these numeric values for each battery (not auto-discovered):

- `<MQTT_TOPIC_ROOT><ix>/voltage` (voltage in V)  
- `<MQTT_TOPIC_ROOT><ix>/current` (current in A)  
- `<MQTT_TOPIC_ROOT><ix>/soc` (SoC %)

---

### Other Published Data

A few more values are published but not automatically discovered:

- **`battery_count`** — number of detected batteries  
- **`base_state`** — overall stack state (`"Charge"`, `"Dischg"`, `"Idle"`, etc.)  
- **`is_normal`** — `1` if all batteries are normal, otherwise `0`  
- **`estPowerAC`** — approximate AC-side power in W (inverter losses considered)

You can manually create MQTT sensors in Home Assistant to track these additional topics.

---

## Home Assistant Energy Integration

If you want to display **kWh** (cumulative energy) in Home Assistant’s Energy dashboard, you need sensors of type “energy” instead of “power.” By default, this firmware publishes instantaneous power in watts (`W`), which Home Assistant does not directly include in the Energy panel. To solve this, you can use Home Assistant’s **integration** platform to convert power (W) into energy (kWh).

Below is an example of how to create two custom sensors—one for battery **in** energy (charging) and one for battery **out** energy (discharging)—which you can then select in Home Assistant’s Energy configuration.

### Example YAML Configuration

```yaml
sensor:
  - platform: integration
    source: sensor.pylontechbattery_pylontech_power_in
    name: "Pylontech Battery Energy In"
    unit_prefix: k
    round: 2
    method: left

  - platform: integration
    source: sensor.pylontechbattery_pylontech_power_out
    name: "Pylontech Battery Energy Out"
    unit_prefix: k
    round: 2
    method: left
```

> **Notes**:
> - **`source`** must match the *power sensor* name in watts that the firmware publishes, as seen in Home Assistant’s Developer Tools → States (e.g., `sensor.pylontechbattery_pylontech_power_in`).
> - **`unit_prefix: k`** converts watt-hours (Wh) to kilowatt-hours (kWh).
> - **`round: 2`** sets the number of decimal places.
> - **`method: left`** is one of the integration methods (other options: `trapezoidal`, etc.).

### Using in the Energy Dashboard

1. **Restart** Home Assistant after adding the above configuration.  
2. Go to **Settings → Devices & Services** or directly **Settings → Energy** (depending on your HA version).  
3. In **Settings → Energy**, add a new energy source or battery entry:
   - Select the newly created sensor, e.g., `sensor.pylontech_battery_energy_in` or `sensor.pylontech_battery_energy_out`.
4. Home Assistant will begin accumulating data for these sensors in kilowatt-hours over time. It may take some minutes or hours to populate graphs and statistics in the Energy dashboard.

With this approach, you keep your firmware simple (publishing power in watts) and let Home Assistant handle the accumulation into kWh. Once you have these “Energy” sensors, you can fully utilize Home Assistant’s Energy dashboard to monitor charging and discharging over time.

