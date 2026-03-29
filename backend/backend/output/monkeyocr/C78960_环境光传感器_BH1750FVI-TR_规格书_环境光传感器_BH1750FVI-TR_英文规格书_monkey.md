Ambient Light Sensor IC Series  

# Digital 16bit Serial Output Type Ambient Light Sensor IC  

BH1750FVI  

No 11046FDT01  

# Descriptions  

BH1750FVI is an digital Ambient Light Sensor IC for I$^{2}$C bus interface. This IC is the most suitable to obtain the ambient light data for adjusting LCD and Keypad backlight power of Mobile phone. It is possible to detect wide range at High resolution. ( 1 - 65535 lx ).  

# Features  

1) I$^{2}$C bus Interface ( f / s Mode Support )  

2) Spectral responsibility is approximately human eye response  

3) Illuminance to Digital Converter  

4) Wide range and High resolution. ( 1 - 65535 lx )  

5) Low Current by power down function  

6) 50Hz / 60Hz Light noise reject-function  

7) 1.8V Logic input interface  

8) No need any external parts  

9) Light source dependency is little. ( ex. Incandescent Lamp. Fluorescent Lamp. Halogen Lamp. White LED. Sun Light )

10) It is possible to select 2 type of I$^{2}$C slave-address.  

11) Adiustable measurement result for influence of optical window  

( It is possible to detect min. 0.11 lx, max. 100000 lx by using this function. )  

12) Small measurement variation (+/- 20%)  

13) The influence of infrared is very small.  

# Applications  

Mobile phone, LCD TV, NOTE PC, Portable game machine, Digital camera, Digital video camera, PDA LCD display  

Absolute Maximum Ratings  

<table><tr><td>Parameter</td><td>Symbol</td><td>Ratings</td><td>Units</td></tr><tr><td>Supply Voltage</td><td>Vmax</td><td>4.5</td><td>V</td></tr><tr><td>Operating Temperature</td><td>Topr</td><td>-40~85</td><td>℃</td></tr><tr><td>Storage Temperature</td><td>Tstg</td><td>-40~100</td><td>℃</td></tr><tr><td>SDA Sink Current</td><td>Imax</td><td>7</td><td>mA</td></tr><tr><td>Power Dissipation</td><td>Pd</td><td>260*</td><td>mW</td></tr></table>  

※ 70mm × 70mm × 1.6mm glass epoxy board. Derating in done at 3.47mW/°C for operating above Ta=25°C  

Operating Conditions  

<table><tr><td rowspan="2" colspan="1">Parameter</td><td rowspan="2" colspan="1">Symbol</td><td rowspan="1" colspan="3">Ratings</td><td rowspan="2" colspan="1">Units</td></tr><tr><td>Min.</td><td>Typ.</td><td>Max.</td></tr><tr><td>Vcc Voltage</td><td>Vcc</td><td>2.4</td><td>3.0</td><td>3.6</td><td>V</td></tr><tr><td>I<sup>2</sup>C Reference Voltage</td><td>VDVI</td><td>1.65</td><td>-</td><td>Vcc</td><td>V</td></tr><tr></tr></table>  

●Electrical Characteristics ( Vcc = 3.0V. DVI = 3.0V. Ta = 25°C. unless otherwise noted )  

<table><tr><td rowspan="2">Parameter</td><td rowspan="2">Symbol</td><td colspan="3">Limits</td><td rowspan="2">Units</td><td rowspan="2">Conditions</td></tr><tr><td>Min.</td><td>Typ.</td><td>Max.</td></tr><tr><td>Supply Current</td><td>Icc1</td><td>—</td><td>120</td><td>190</td><td>μA</td><td>Ev=100lx<sup>※1</sup></td></tr><tr><td>Powerdown Current</td><td>Icc2</td><td>—</td><td>0.01</td><td>1.0</td><td>μA</td><td>No input Light</td></tr><tr><td>Peak Wave Length</td><td>λp</td><td>—</td><td>560</td><td>—</td><td>nm</td><td></td></tr><tr><td>Measurement Accuracy</td><td>S/A</td><td>0.96</td><td>1.2</td><td>1.44</td><td>times</td><td>Sensor out / Actual Ix <br>EV = 1000lx<sup>※1,※2</sup></td></tr><tr><td>Dark (0lx) Sensor out</td><td>S0</td><td>0</td><td>0</td><td>3</td><td>count</td><td>H-Resolution Mode<sup>※3</sup></td></tr><tr><td>H-Resolution Mode Resolution</td><td>rHR</td><td>—</td><td>1</td><td>—</td><td>lx</td><td></td></tr><tr><td>L-Resolution Mode Resolution</td><td>rLR</td><td>—</td><td>4</td><td>—</td><td>lx</td><td></td></tr><tr><td>H-Resolution Mode<br>Measurement Time</td><td>tHR</td><td>—</td><td>120</td><td>180</td><td>ms</td><td></td></tr><tr><td>L-Resolution Mode<br>Measurement Time</td><td>tLR</td><td>—</td><td>16</td><td>24</td><td>ms</td><td></td></tr><tr><td>Incandescent /<br>Fluorescent Sensor out ratio</td><td>rIF</td><td>—</td><td>1</td><td>—</td><td>times</td><td>EV = 1000lx</td></tr><tr><td>ADDR Input 'H' Voltage</td><td>V<sub>AH</sub></td><td>0.7 * VCC</td><td>—</td><td>—</td><td>V</td><td></td></tr><tr><td>ADDR Input 'L' Voltage</td><td>V<sub>AL</sub></td><td>—</td><td>—</td><td>0.3 * VCC</td><td>V</td><td></td></tr><tr><td>DVI Input 'L' Voltage</td><td>V<sub>DVL</sub></td><td>—</td><td>—</td><td>0.4</td><td>V</td><td></td></tr><tr><td>SCL, SDA Input 'H' Voltage 1</td><td>V<sub>IH1</sub></td><td>0.7 * DVI</td><td>—</td><td>—</td><td>V</td><td>DVI ≥ 1.8V</td></tr><tr><td>SCL, SDA Input 'H' Voltage 2</td><td>V<sub>IH2</sub></td><td>1.26</td><td>—</td><td>—</td><td>V</td><td>1.65V ≤ DVI <1.8V</td></tr><tr><td>SCL, SDA Input 'L' Voltage 1</td><td>V<sub>IL1</sub></td><td>—</td><td>—</td><td>0.3 * DVI</td><td>V</td><td>DVI ≥ 1.8V</td></tr><tr><td>SCL, SDA Input 'L' Voltage 2</td><td>V<sub>IL2</sub></td><td>—</td><td>—</td><td>DVI - 1.26</td><td>V</td><td>1.65V ≤ DVI < 1.8V</td></tr><tr><td>SCL, SDA, ADDRESS<br>Input 'H' Current</td><td>I<sub>IH</sub></td><td>—</td><td>—</td><td>10</td><td>μA</td><td></td></tr><tr><td>SCL, SDA, ADDRESS<br>Input 'L' Current</td><td>I<sub>IL</sub></td><td>—</td><td>—</td><td>10</td><td>μA</td><td></td></tr><tr><td>I<sup>2</sup>C SCL Clock Frequency</td><td>f<sub>SCL</sub></td><td>—</td><td>—</td><td>400</td><td>KHz</td><td></td></tr><tr><td>I<sup>2</sup>C Bus Free Time</td><td>t<sub>BUF</sub></td><td>1.3</td><td>—</td><td>—</td><td>μs</td><td></td></tr><tr><td>I<sup>2</sup>C Hold Time (repeated)<br>START Condition</td><td>t<sub>HDSTA</sub></td><td>0.6</td><td>—</td><td>—</td><td>μs</td><td></td></tr><tr><td>I<sup>2</sup>C Set up time<br>for a Repeated START Condition</td><td>t<sub>SUSTA</sub></td><td>0.6</td><td>—</td><td>—</td><td>μs</td><td></td></tr><tr><td>I<sup>2</sup>C Set up time<br>for a Repeated STOP Condition</td><td>t<sub>SUSTD</sub></td><td>0.6</td><td>—</td><td>—</td><td>μs</td><td></td></tr><tr><td>I<sup>2</sup>C Data Hold Time</td><td>t<sub>HDDAT</sub></td><td>0</td><td>—</td><td>0.9</td><td>μs</td><td></td></tr><tr><td>I<sup>2</sup>C Data Setup Time</td><td>t<sub>SUDAT</sub></td><td>100</td><td>—</td><td>—</td><td>ns</td><td></td></tr><tr><td>I<sup>2</sup>C 'L' Period of the SCL Clock</td><td>t<sub>LOW</sub></td><td>1.3</td><td>—</td><td>—</td><td>μs</td><td></td></tr><tr><td>I<sup>2</sup>C 'H' Period of the SCL Clock</td><td>t<sub>HIGH</sub></td><td>0.6</td><td>—</td><td>—</td><td>μs</td><td></td></tr><tr><td>I<sup>2</sup>C SDA Output 'L' Voltage</td><td>VOL</td><td>0</td><td>—</td><td>0.4</td><td>V</td><td>IOL = 3 mA</td></tr><tr></tr></table>  

※1 White LED is used as optical source.
※2 Measurement Accuracy typical value is possible to change '1' by "Measurement result adjustment function".
※3 Use H-resolution mode or H-resolution mode2 if dark data ( less than 10 lx ) is need.  

Reference Data  

![](images/5327343502efd8c5c0040f566011186df1b02396e9515c819ed79840d0eb07f5.jpg)  

Fig.1 Spectral Response  

![](images/3a36b12225ce8524895062aa677a9eaaa98160b4c0781ef805a12e09587bd228.jpg)  

Measurement Result 1  

![](images/2da49bdf7bfac2b2329fe70800faea22180cd4a64220c1c01d613e4817357187.jpg)  

Fig.3 Illuminance - Measuremnet Result 2  

![](images/1eb53abc6bd843cd37bcc02d7ca2a60c804b1c300f23c3fd6507313a0963dde6.jpg)  

Fig.4 Directional Characteristics 1  

![](images/fd5d7033c0cc6b7fbaaf23078c9d05e292c1c43b5f6b8854780c772ccbdc8e39.jpg)  

Fig.5 Directional Characteristics 2  

![](images/078b82b1b240f41f6ebc512bf08ce3d13f061ae3a4ce09cee372ef94fc07b939.jpg)  

Fig.6 Dark Response  

![](images/b84865f9d89f2af2514c1051438f555defef45b2fdcfd43bfd795cf5b6fd991b.jpg)  

Fig.7 Measurement Accuracy Temperature Dependency  

![](images/891f05605fa6cee6c416703fc169fdd2021d000c5de627fac41789b208c0e8b9.jpg)  

Fig.8 Light Source Dependency ( Fluorescent Light is set to '1' )  

![](images/48d4a69bf8c25d4cb53b9a365c05f84cf9f5fb3e4d4da06b91d9e4daa5e0235a.jpg)  

( During measurement )  

![](images/34abddb53b9b8f8306590c4aa6aebcef37a0fd74292dafe292dee26dad65a70d.jpg)  

Fig.10 VCC – ICC@0 Lx
( POWER DOWN )  

![](images/a1db140abef497dec6070e1e38a683ab97e0d9c33dc187643e450a9eab1cbf51.jpg)  

Fig.11 Measurement Result VCC Dependency  

![](images/124ca47d6ffca0018697cf4a99c2b4db62314a9fc2e1a83afb277900babb1ac5.jpg)  

Fig.12 Measurement Result DVI Dependency  

Block Diagram  

![](images/c158a37939ed89643111361d61a9478c5c513c5019e63c6c201e64e6c5ed452e.jpg)  

# Block Diagram Descriptions  

- PD  

Photo diode with approximately human eye response.  

- AMP  

Integration-OPAMP for converting from PD current to Voltage.  

- ADC  

AD converter for obtainment Digital 16bit data.  

- Loaic + I$^{2}$C Interface  

Ambient Light Calculation and I$^{2}$C BUS Interface. It is including below register.  

Data Register → This is for registration of Ambient Light Data. Initial Value is "0000 0000 0000 0000".  

Measurement Time Register → This is for registration of measurement time. Initial Value is "0100_0101".
- OSC  

Internal Oscillator ( typ. 320kHz ). It is CLK for internal logic.  

# Measurement Procedure  

![](images/4a12e4e53090fcc34c4b4b024e9397c7ed9a238d9e3f3ae0b6a00e23790c703f.jpg)  

* "Power On" Command is possible to omit  

Instruction Set Architecture  

<table><tr><td>Instruction</td><td>Opcode</td><td>Comments</td></tr><tr><td>PowerDown</td><td>0000_0000</td><td>Noactive state.</td></tr><tr><td>PowerOn</td><td>0000_0001</td><td>Waiting formeasurementcommand.</td></tr><tr><td>Reset</td><td>0000_0111</td><td>ResetData registervalue. Resetcommandis notacceptablein PowerDownmode.</td></tr><tr><td>ContinuouslyH-ResolutionMode</td><td>0001_0000</td><td>Startmeasurementat1xresolution. MeasurementTime is typically 120ms.</td></tr><tr><td>ContinuouslyH-ResolutionMode2</td><td>0001_0001</td><td>Startmeasurementat0.5xresolution. MeasurementTime is typically 120ms.</td></tr><tr><td>ContinuouslyL-ResolutionMode</td><td>0001_0011</td><td>Startmeasurementat4xresolution. MeasurementTime is typically 16ms.</td></tr><tr><td>OneTimeH-ResolutionMode</td><td>0010_0000</td><td>Startmeasurementat1xresolution. MeasurementTime is typically 120ms. It is automatically set to PowerDownmodeaftermeasurement.</td></tr><tr><td>OneTimeH-ResolutionMode2</td><td>0010_0001</td><td>Startmeasurementat0.5xresolution. MeasurementTime is typically 120ms. It is automatically set to PowerDownmode after measurement.</td></tr><tr><td>OneTimeL-ResolutionMode</td><td>0010_0011</td><td>Startmeasurementat4xresolution. MeasurementTime is typically 16ms. It is automatically set to PowerDownmode after measurement.</td></tr><tr><td>ChangeMeasurementtime<br>(Highbit)</td><td>01000_MT[7,6,5]</td><td>Changemeasurementtime.<br>※Please refer"adjustmeasurementresultforinfluenceofopticalwindow."</td></tr><tr><td>ChangeMeasurementtime<br>(Lowbit)</td><td>011_MT[4,3,2,1,0]</td><td>Changemeasurementtime.<br>※Please refer"adjustmeasurementresultforinfluenceofopticalwindow."</td></tr><tr></tr></table>  

※ Don't input the other opecode.  

Measurement mode explanation  

<table><tr><td>Measurement Mode</td><td>Measurement Time.</td><td>Resolution</td></tr><tr><td>H-resolution Mode2</td><td>Typ.120ms.</td><td>0.5lx</td></tr><tr><td>H-Resolution Mode</td><td>Typ.120ms.</td><td>1lx.</td></tr><tr><td>L-Resolution Mode</td><td>Typ.16ms.</td><td>4lx.</td></tr></table>  

We recommend to use H-Resolution Mode.  

Measurement time ( integration time ) of H-Resolution Mode is so long that some kind of noise( including in 50Hz / 60Hz noise ) is rejected. And H-Resolution Mode is 1 I x resolution so that it is suitable for darkness ( less than 10 lx ) H-resolution mode2 is also suitable to detect for darkness.  

# Explanation of Asynchronous reset and Reset command "0000 0111"  

# 1) Asynchronous reset  

All registers are reset. It is necessary on power supply sequence. Please refer "Timing chart for VCC and DVI power supply sequence" in this page. It is power down mode during DVI = 'L'.  

# 2) Reset command  

Reset command is for only reset Illuminance data register. ( reset value is '0' ) It is not necessary even power supply sequence.It is used for removing previous measurement result. This command is not working in power down mode, so that please set the power on mode before input this command.  

# ●Timing chart for VCC and DVI power supply sequence  

DVI is I$^{2}$C bus reference voltage terminal. And it is also asynchronous reset terminal. It is necessary to set to 'L' after Vcc is supplied. In DVI 'L' term, internal state is set to Power Down mode.  

1) Recommended Timing chart1 for VCC and DVI supply.  

![](images/7054ced48851635d8fd934cca7da3151a5dcdc857de11711516ac6cc8de09269.jpg)  

2) Timing chart2 for VCC and DVI supply.  

![](images/f676f86dc211b32b7c3d46c465766492795e0e69e10be363eebffca90aff1bf9.jpg)  

ADDR, SDA, SCL is not stable if DVI 'L' term ( 1us ) is not given by systems. In this case, please connect the resistors ( approximately 100kOhm ) to ADDRESS without directly connecting to VCC or GND, because it is 3 state buffer for Internal testing.  

Measurement sequence example from "Write instruction" to "Read measurement result"  

ex1) Continuously H-resolution mode ( ADDRESS = 'L' )  

![](images/408a939a7e8b06c6d007c1f6e94ad362ee4fe7ef6cda66ff1260a6110cbd6532.jpg)  

from Master to Slave  

![](images/033bf99fd439c24c009f5aff6c1d06bd60443b435805f54a5fb4218f63d9ff8a.jpg)  

from Slave to Master  

① Send "Continuously H-resolution mode " instruction  

<table><tr><td>ST</td><td>0100011</td><td>0</td><td>Ack</td><td>00010000</td><td>Ack</td><td>SP</td></tr><tr></tr></table>  

② Wait to complete 1st H-resolution mode measurement.( max. 180ms. )  

③ Read measurement result.  

<table><tr><td>ST</td><td>0100011</td><td>1</td><td>Ack</td><td>High Byte [ 15:8 ]</td><td>Ack</td></tr></table>  

<table><tr><td>Low Byte [7:0]</td><td>ACK</td><td>SP</td></tr></table>  

How to calculate when the data High Byte is "1000011" and Low Byte is "10010000"
( $2^{15} + 2^{9} + 2^{8} + 2^{7} + 2^{4}$ ) / 1.2 ≡ 28067 [lx]  

The result of continuously measurement mode is updated.( 120ms.ty at H-resolution mode, 16ms.ty at L-resolution mode )  

# ex2) One time L-resolution mode ( ADDRESS = 'H')  

① Send "One time L-resolution mode" instruction  

<table><tr><td>ST</td><td>1011100</td><td>0</td><td>Ack</td><td>00100011</td><td>Ack</td><td>SP</td></tr><tr></tr></table>  

② Wait to complete L-resolution mode measurement.( max. 24ms. )  

③ Read measurement result  

<table><tr><td>ST</td><td>1011100</td><td>1</td><td>Ack</td><td>High Byte [ 15:8 ]</td><td>Ack</td></tr></table>  

<table><tr><td>Low Byte [7:0]</td><td>ACK</td><td>SP</td></tr></table>  

How to calculate when the data High Bvte is "00000001" and Low Bvte is "00010000"  

$$
\textbf { ( 2 ^ { 8 } + 2 ^ { 4 } ) / 1 . 2 \div 2 2 7 [ \, \mathrm { l x } \, ] }
$$  

In one time measurement, Statement moves to power down mode after measurement completion.If updated result is neec then please resend measurement instruction.  

# Application circuit example of DVI terminal  

The DVI terminal is an asynchronous reset terminal. Please note that there is a possibility that IC doesn't operate normally if the reset section is not installed after the start-up of Vcc.  

(Please refer to the paragraph of "Timing chart for Vcc and DVI power supply sequence" )  

The description concerning SDA and the terminal SCL is omitted in this application circuit example. Please design the application the standard of the I2C bus as it finishes being satisfactory. Moreover, the description concerning the terminal ADDRESS is omitted. Please refer to the paragraph of "Timing chart for Vcc and DVI power supply sequence" about the terminal ADDRESS design.  

ex 1) The control signal line such as CPU is connected.  

![](images/e6c05c62e976d0fe5dccb4d13395fb69a5458ddaa8fa23695d239cb156d396e4.jpg)  

# ex 2) Reset IC is used.  

1. For Reset IC of the Push-Pull type  

![](images/a78aebfa82260e8966ce4da58e10d00502c319677d8d33f07ceacaf8c524e67c.jpg)  

2. For Reset IC of the Open drain output  

![](images/2e6c535a484415dae7edf601281819dd4d55a4b04b297b60d42864f883341b16.jpg)  

ex 3) A different power supply is used.  

![](images/000a552cd0853921ab64b771bf8804430eace99f8d2ed5b013dc3d5e464d6ee9.jpg)  

Power supply of DVI must stand up later than power supply of VCC stand up, because it is necessary to secure reset section ( 1µs or more ).  

ex 4) LPF using CR is inserted between VCC and DVI.  

This method has the possibility that the Reset section of turning on the power supply can not satisfied. cannot be satisfied. Please design the set considering the characteristic of the power supply enough.  

![](images/38b9184dea6fffae95cd7f3725a455b6fe51b69dc697f505cf20c68c4b11add3.jpg)  

Notes when CR is inserted between VCC and DVI  

※ Please note that there is a possibility that reset section ( 1µs ) can not be satisfied because the power supply is turned on when the rise time of VCC is slow
※ When VCC is turned off, the DVI voltage becomes higher than VCC voltage but IC destruction is not occured if recommended constant
( R1 = 1kOhm. C1 = 1µF ) is used.  

※ Please note that there is a possibility that Reset section (1$\mu$sec) cannot be satisfied if wait time is not enough long after turning off VCC. (It is necessary to consider DVI voltage level after turning off VCC.)  

![](images/4664503aa1421e808e8221f34a1dc97f0f8e288fa8762e3f6d3bf4067f4b6d95.jpg)  

* Please do the application design to secure Reset section 1us or more after the reclosing of the power supply.  

♦ Example of designing set when CR ( C = 1µF, R = 1kΩ ) is inserted between VCC and DVI with VCC=2.8V  

①The rise time to 0→2.4V of VCC must use the power supply of 100$\mu$s or less.  

②Please wait 25ms or more after VCC turn off ( VCC <= 0.05V ), because it is necessary to secure reset section ( 1µs or more ).  

![](images/1e5b74e2f4f8534af33cc71151058a5a2c693fb38e8ed0fbb38d5c303a1d26c8.jpg)  

* Please do the application design to secure Reset section 1us or more after the reclosing of the power supply.  

# I$^{2}$C Bus Access  

# 1) I$^{2}$C Bus Interface Timing chart  

Write measurement command and Read measurement result are done by I$^{2}$C Bus interface. Please refer the formally specification of I$^{2}$C Bus interface. and follow the formally timing chart.  

![](images/d9522498ef2b9b8e04224cf3889c48164d8f1b39730ef027e0ece7a5047c1b35.jpg)  

# 2) Slave Address  

Slave Address is 2 types, it is determined by ADDRESS Terminal
ADDR = 'H' (ADDR $\geq$ 0.7VCC) → "1011100"
ADDR = 'L' (ADDR $\leq$ 0.3VCC) → "0100011"  

# 3) Write Format  

BH1750FVI is not able to accept plural command without stop condition. Please insert SP every 1 Opcode  

<table><tr><td>ST</td><td>Slave Address</td><td>R/W 0</td><td>Ack</td><td colspan="4">Opcude</td><td>Ack</td><td>SP</td></tr></table>  

# 4) Read Format  

<table><tr><td>ST</td><td>Slave Address</td><td>R/W 1</td><td>Ack</td><td>2<sup>15</sup> 2<sup>14</sup> 2<sup>13</sup> 2<sup>12</sup> 2<sup>11</sup> 2<sup>10</sup> 2<sup>9</sup> 2<sup>8</sup></td><td>High Byte[15:8]</td><td>Ack</td></tr></table>  

<table><tr><td>2<sup>7</sup> 2<sup>6</sup> 2<sup>5</sup> 2<sup>4</sup> 2<sup>3</sup> 2<sup>1</sup> 2<sup>0</sup></td><td>Low Byte [7:0]</td></tr><tr><td>ACK</td><td>SP</td></tr></table>  

![](images/10018d5cbda4a3ae5ff9d994a1e89e18ab98308b8775c11d4cc73dba8aa6257c.jpg)  

from Master to Slave  

![](images/0846bc8428353a410e4bf2efb5a0a11fdfa381be4ffac5ce20cb5b5dad818438.jpg)  

from Slave to Master  

ex)  

High Byte = "1000_0011"

Low Byte  = "1001_0000"

$(2^{15} + 2^{9} + 2^{8} + 2^{7} + 2^{4}) / 1.2 \div 28067$ [ lx]  

* I$^{2}$C BUS is trademark of Phillips Semiconductors. Please refer formality specification.  

# ●Adjust measurement result for influence of optical window. (sensor sensitivity adjusting)  

BH1750FVI is possible to change sensor sensitivity. And it is possible to cancel the optical window influence (difference with / without optical window) by using this function. Adjust is done by changing measurement time. For example, when transmission rate of optical window is 50% (measurement result becomes 0.5 times if optical window is set), influence of optical window is ignored by changing sensor sensitivity from default to 2 times  

Sensor sensitivity is shift by changing the value of MTreg (measurement time register). MTreg value has to set 2 times if target of sensor sensitivity is 2 times. Measurement time is also set 2 times when MTreg value is changed from default to 2 times.  

ex) Procedure for changing target sensor sensitivity to 2 times.  

Please change Mtheta from "0100 0101" ( default ) to "1000 1010" ( default * 2 ).  

1) Changing High bit of MTreq  

<table><tr><td>ST</td><td>Slave Address</td><td>R/W 0</td><td>Ack</td><td>01000_100</td><td>Ack</td><td>SP</td></tr></table>  

2) Changing Low bit of MTreq  

<table><tr><td>ST</td><td>Slave Address</td><td>R/W 0</td><td>Ack</td><td>011_01010</td><td>Ack</td><td>SP</td></tr></table>  

3) Input Measurement Command  

<table><tr><td>ST</td><td>Slave Address</td><td>R/W 0</td><td>Ack</td><td>0001_0000</td><td>Ack</td><td>SP</td></tr></table>  

* This example is High Resolution mode. but it accepts the other measurement.  

4) After about 240ms, measurement result is registered to Data Register.
( High Resolution mode is typically 120ms, but measurement time is set twice. )  

The below table is seeing the chan$q$able range of MTreq.  

<table><tr><td colspan="2"></td><td>Min.</td><td>Typ.</td><td>Max.</td></tr><tr><td rowspan="2">changeable<br>range of MTrig</td><td>binary</td><td>0001_1111<br>(sensitivity:default*0.45)</td><td>0100_0101<br>default</td><td>1111_1110<br>(sensitivity:default*3.68)</td></tr><tr><td>decimal</td><td>31<br>(sensitivity:default*0.45)</td><td>69<br>default</td><td>254<br>(sensitivity:default*3.68)</td></tr><tr></tr></table>  

It is possible to detect 0.23lx by using this function at H-resolution mode. And it is possible to detect 0.11lx by using this function at H-resolution mode2.  

The below formula is to calculate illuminance per 1 count.  

H-reslution mode : Illuminance per 1 count ( lx / count ) = $1 / 1.2 * (69 / X)$

H-reslution mode2 : Illuminance per 1 count ( lx / count ) = $1 / 1.2 * (69 / X) / 2$  

1.2 : Measurement accuracy
69 : Default value of MTreg ( dec )
X : MTreg value  

The below table is seeing the detail of resolution.  

<table><tr><td>Mregの値</td><td>lx / count<br>at H-resolutin mode</td><td>lx / count<br>at H-resolution mode2</td></tr><tr><td>0001_1111</td><td>1.85</td><td>0.93</td></tr><tr><td>0100_0101</td><td>0.83</td><td>0.42</td></tr><tr><td>1111_1110</td><td>0.23</td><td>0.11</td></tr></table>  

# H-Resolution Mode2  

H-resolution mode2 is 0.5lx ( typ. ) resolution mode. It is suitable if under less than 10 lx measure ment data is necessary. This measurement mode supports " Adjust measurement result for influence of optical window ". Please refer it. It is possible to detect min. 0.11 lx by using H-resolution mode2.  

Instruction set architecture for H-resolution mode2  

<table><tr><td>Instruction</td><td>Opecode</td><td>Comments</td></tr><tr><td>Continuously H-Resolution Mode2</td><td>0001_0001</td><td>Start measurement at 0.5lx resolution. Measurement Time is typically 120ms.</td></tr><tr><td>One Time H-Resolution Mode 2</td><td>0010_0001</td><td>Start measurement at 0.5lx resolution. Measurement Time is typically 120ms. It is automatically set to Power Down mode after measurement.</td></tr><tr></tr></table>  

Measurement sequence example from "Write instruction" to "Read measurement result"  

ex) Continuously H-resolution mode2 ( ADDRESS = 'L')  

![](images/f30d71f5f4523ea7f27c89851442756b3e540e39f6572640a2805f6f69ba2823.jpg)  

from Master to Slave  

![](images/2c33874470a1d8d0665d9549775fda9c40d5ddb12d22e616895ae920bfbaa3cd.jpg)  

from Slave to Master  

① Send "Continuously H-resolution mode2" instruction  

<table><tr><td>ST</td><td>0100011</td><td>0</td><td>Ack</td><td>00010001</td><td>Ack</td><td>SP</td></tr><tr></tr></table>  

② Wait to complete 1st H-resolution mode2 measurement.( max. 180ms. )  

③ Read measurement result.  

<table><tr><th>ST</th><th>0100011</th><th>1</th><th>Ack</th><th>2<sup>14</sup> 2<sup>13</sup> 2<sup>12</sup> 2<sup>11</sup> 2<sup>10</sup> 2<sup>9</sup> 2<sup>8</sup> 2<sup>7</sup></th><th colspan="2">High Byte [15:8]</th><th>Ack</th></tr><tr><td></td><td colspan="3"></td><td colspan="2">Low Byte [7:0]</td><td>ACK</td><td>SP</td></tr><tr><td></td><td>2<sup>6</sup> 2<sup>5</sup> 2<sup>4</sup> 2<sup>3</sup> 2<sup>2</sup> 2<sup>1</sup> 2<sup>-1</sup></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>  

How to calculate when the data High Byte is "00000000" and Low Byte is "00010010"  

$$
( 2 ^ { 3 } + 2 ^ { 0 } ) / 1 . 2 \div 7 . 5 \lfloor \mathrm { ~ x ~ } \rfloor
$$  

Terminal Description  

<table><tr><td>PIN No.</td><td>Terminal Name</td><td>Equivalent Circuit</td><td>Function</td></tr><tr><td>1</td><td>VCC</td><td></td><td>Power Supply Terminal</td></tr><tr><td>2</td><td>ADDR</td><td><g></g></td><td>I<sup>2</sup>C Slave-address Terminal<br>ADDR='H'(ADDR≥0.7Vcc)<br>"101100"<br>ADDR='L'(ADDR≤0.3Vcc)<br>"0100011"<br>ADDR Terminal is designed as 3 state buffer<br>for internal test.So that please take care of<br>Vcc and DVI supply procedure.Please see<br>P6.</td></tr><tr><td>3</td><td>GND</td><td></td><td>GND Terminal</td></tr><tr><td>4</td><td>SDA</td><td><g></g></td><td>I<sup>2</sup>C bus Interface SDA Terminal</td></tr><tr><td>5</td><td>DVI</td><td><g></g></td><td>SDA, SCL Reference Voltage Terminal<br>And DVI Terminal is also asynchronous<br>Reset for internal registers.So that please set<br>to'L'(at least 1μs,DVI<=0.4V) after Vcc<br>is supplied.BH1750FVI is pulled down by<br>150kOhm while DVI='L'.</td></tr><tr><td>6</td><td>SCL</td><td><g></g></td><td>I<sup>2</sup>C bus Interface SCL Terminal</td></tr></table>  

※These values are design-value, not guaranteed.  

# Package Outlines  

![](images/07d068f4d7b2b1f6cc07182c24ebdb5a263109a74686bd147b672d93fa04b95c.jpg)  

# The method of distinguishing 1pin.  

There is some method of distinguishing 1pin.  

① Distinguishing by 1Pin wide-lead  

② Distinguishing by die pattern  

③ Distinguishing by taper part of 1-3pin side  

② (by die patern) is the easiest method to distinguish by naked eye.  

![](images/0b56884c67ac0d2dbc621df84274e7a4cbc42a3b4c467108b51042fdcbe2af56.jpg)  

![](images/484b07d2c76184ec7ce288ba68d8de6e48f51587ea74e3d9c2413928e0d08837.jpg)  

# Cautions on use  

# 1) Absolute Maximum Ratings  

An excess in the absolute maximum ratings, such as supply voltage ( Vmax ), temperature range of operating conditions ( Topr ), etc., can break down devices, thus making impossible to identify breaking mode such as a short circuit or an open circuit. If any special mode exceeding the absolute maximum ratings is assumed, consideration should be given to take physical safety measures including the use of fuses, etc.  

# 2) GND voltage  

Make setting of the potential of the GND terminal so that it will be maintained at the minimum in any operating state. Furthermore, check to be sure no terminals are at a potential lower than the GND voltage including an actual electric transient.  

# 3) Short circuit between terminals and erroneous mountinga  

In order to mount ICs on a set PCB, pay thorough attention to the direction and offset of the ICs. Erroneous mounting can break down the ICs. Furthermore, if a short circuit occurs due to foreign matters entering between terminals or between the terminal and the power supply or the GND terminal. the ICs can break down.  

# 4) Operation in strong electromagnetic field  

Be noted that using ICs in the strong electromagnetic field can malfunction them.  

# 5) Inspection with set PCB  

On the inspection with the set PCB, if a capacitor is connected to a low-impedance IC terminal, the IC can suffer stress. Therefore, be sure to discharge from the set PCB by each process. Furthermore, in order to mount or dismount the set PCB to/from the jig for the inspection process, be sure to turn OFF the power supply and then mount the set PCB to the jig After the completion of the inspection, be sure to turn OFF the power supply and then dismount it from the jig. In addition, for protection against static electricity, establish a ground for the assembly process and pay thorough attention to the transportation and the storage of the set PCB.  

# 6) Input terminals  

In terms of the construction of IC, parasitic elements are inevitably formed in relation to potential. The operation of the parasitic element can cause interference with circuit operation, thus resulting in a malfunction and then breakdown of the input terminal. Therefore, pay thorough attention not to handle the input terminals; such as to apply to the input terminals a voltage lower than the GND respectively, so that any parasitic element will operate. Furthermore, do not apply a voltage to the input terminals when no power supply voltage is applied to the IC. In addition, even if the power supply voltage is applied, apply to the input terminals a voltage lower than the power supply voltage or within the guaranteed value of electrical characteristics.  

# 7) Thermal design  

Perform thermal design in which there are adequate margins by taking into account the power dissipation ( Pd ) in actual states of use.  

# 8) Treatment of package  

Dusts or scratch on the photo detector mav affect the optical characteristics. Please handle it with care  

# 9) Rush current  

When power is first supplied to the CMOS IC, it is possible that the internal logic may be unstable and rush current may flow instantaneously. Therefore, give special consideration to power coupling capacitance, power wiring, width of GND wiring. and routing of connections.  

# 10) The exposed central pad on the back side of the package  

There is an exposed central pad on the back side of the package. But please do it non connection. ( Don't solder, and don't do electrical connection ) Please mount by Footprint dimensions described in the Jisso Information for WSOF6I. This pad is GND level, therefore there is a possibility that LSI malfunctions and heavy-current is generated.  

Ordering part number  

![](images/12d5f048b1ba715d08efdad0abdfccad62526d124dc1a3f0fe1742b75627fc92.jpg)  

WSOF6I  

![](images/7b2c7f746e56b34de0de478a0bc54fa907d8f3e40408b1b46304caa7a7b0ef68.jpg)  

# Notice  

# Precaution on using a ROHM Products  

1. Our Products are designed and manufactured for application in ordinary electronic equipments (such as AV equipment, OA equipment, telecommunication equipment, home electronic appliances, amusement equipment, etc.). If you intend to use our Products in devices requiring extremely high reliability (such as medical equipment (Note 1), transport equipment, traffic equipment, aircraft/spacescraft, nuclear power controllers, fuel controllers, car equipment including car accessories, safety devices, etc.) and whose malfunction or failure may cause loss of human life, bodily injury or serious damage to property ("Specific Applications"), please consult with the ROHM sales representative in advance. Unless otherwise agreed in writing by ROHM in advance, ROHM shall not be in any way responsible or liable for any damages, expenses or losses incurred by you or third parties arising from the use of any ROHM's Products for Specific Applications.  

(Note1) Medical Equipment Classification of the Specific Applications  

<table><tr><td>JAPAN</td><td>USA</td><td>EU</td><td>CHINA</td></tr><tr><td>CLASSⅢ</td><td rowspan="2">CLASSⅢ</td><td>CLASSⅡb</td><td rowspan="2">CLASSⅢ</td></tr><tr><td>CLASSⅣ</td><td>CLASSⅢ</td></tr></table>  

2. ROHM designs and manufactures its Products subject to strict quality control system. However, semiconductor products can fail or malfunction at a certain rate. Please be sure to implement, at your own responsibilities, adequate safety measures including but not limited to fail-safe design against the physical injury, damage to any property, which a failure or malfunction of our Products may cause. The following are examples of safety measures:  

[a] Installation of protection circuits or other protective devices to improve system safety
[b] Installation of redundant circuits to reduce the impact of single or multiple circuit failure  

3. Our Products are designed and manufactured for use under standard conditions and not under any special or extraordinary environments or conditions, as exemplified below. Accordingly, ROHM shall not be in any way responsible or liable for any damages, expenses or losses arising from the use of any ROHM's Products under any special or extraordinary environments or conditions. If you intend to use our Products under any special or extraordinary environments or conditions (as exemplified below), your independent verification and confirmation of product performance, reliability, etc. prior to use, must be necessary:  

[a] Use of our Products in any types of liquid, including water, oils, chemicals, and organic solvents  

[b] Use of our Products outdoors or in places where the Products are exposed to direct sunlight or dust  

[c] Use of our Products in places where the Products are exposed to sea wind or corrosive gases, including Cl₂, H₂S. NH₃. SO₂. and NO₂  

[Id] Use of our Products in places where the Products are exposed to static electricity or electromagnetic waves  

If sealing or coating our Products with resin or other coating materials  

[g] Use of our Products without cleaning residue of flux (even if you use no-clean type fluxes, cleaning residue of flux is recommended); or Washing our Products by using water or water-soluble cleaning agents for cleaning residue after soldering  

[h] Use of the Products in places subject to dew condensation  

4. The Products are not subject to radiation-proof design.  

5. Please verify and confirm characteristics of the final or mounted products in using the Products.  

6. In particular, if a transient load (a large amount of load applied in a short period of time, such as pulse. is applied, confirmation of performance characteristics after on-board mounting is strongly recommended. Avoid applying power exceeding normal rated power; exceeding the power rating under steady-state loading condition may negatively affect product performance and reliability.  

7. De-rate Power Dissipation (Pd) depending on Ambient temperature (Ta). When used in sealed area, confirm the actual ambient temperature.  

8. Confirm that operation temperature is within the specified range described in the product specification.  

9. ROHM shall not be in any way responsible or liable for failure induced under deviant condition from what is defined in this document.  

# Precaution for Mounting / Circuit board design  

1. When a highly active halogenous (chlorine, bromine, etc.) flux is used, the residue of flux may negatively affect product performance and reliability.  

2. In principle, the reflow soldering method must be used; if flow soldering method is preferred, please consult with the ROHM representative in advance.  

For details. please refer to ROHM Mounting specification  

# Precautions Regarding Application Examples and External Circuits  

1. If change is made to the constant of an external circuit, please allow a sufficient margin considering variations of the characteristics of the Products and external components, including transient characteristics, as well as static characteristics.  

2. You agree that application notes, reference designs, and associated data and information contained in this document are presented only as guidance for Products use. Therefore, in case you use such information, you are solely responsible for it and you must exercise your own independent verification and judgment in the use of such information contained in this document. ROHM shall not be in any way responsible or liable for any damages, expenses or losses incurred by you or third parties arising from the use of such information.  

# Precaution for Electrostatic  

This Product is electrostatic sensitive product, which may be damaged due to electrostatic discharge. Please take proper caution in your manufacturing process and storage so that voltage exceeding the Products maximum rating will not be applied to Products. Please take special care under dry condition (e.g. Grounding of human body / equipment / solder iron, isolation from charged objects, setting of ionizer, friction prevention and temperature / humidity control).  

# Precaution for Storage / Transportation  

1. Product performance and soldered connections may deteriorate if the Products are stored in the places where: [a] the Products are exposed to sea winds or corrosive gases, including Cl2, H2S, NH3, SO2, and NO2 [b] the temperature or humidity exceeds those recommended by ROHM [c] the Products are exposed to direct sunshine or condensation [d] the Products are exposed to high Electrostatic  

2. Even under ROHM recommended storage condition, solderability of products out of recommended storage time period may be degraded. It is strongly recommended to confirm solderability before using Products of which storage time is exceeding the recommended storage time period.  

3. Store / transport cartons in the correct direction, which is indicated on a carton with a symbol. Otherwise bent leads may occur due to excessive stress applied when dropping of a carton.  

4. Use Products within the specified time after opening a humidity barrier bag. Baking is required before using Products of which storage time is exceeding the recommended storage time period.  

# Precaution for Product Label  

QR code printed on ROHM Products label is for ROHM's internal use only.  

# Precaution for Disposition  

When disposing Products please dispose them properly using an authorized industry waste company.  

# Precaution for Foreian Exchange and Foreian Trade act  

Since our Products might fall under controlled goods prescribed by the applicable foreign exchange and foreign trade act, please consult with ROHM representative in case of export.  

# Precaution Regarding Intellectual Property Rights  

1. All information and data including but not limited to application example contained in this document is for reference only. ROHM does not warrant that foregoing information or data will not infringe any intellectual property rights or any other rights of any third party regarding such information or data. ROHM shall not be in any way responsible or liable for infringement of any intellectual property rights or other damages arising from use of such information or data.:  

2. No license, expressly or implied, is granted hereby under any intellectual property rights or other rights of ROHM or any third parties with respect to the information contained in this document.  

# Other Precaution  

1. This document may not be reprinted or reproduced, in whole or in part, without prior written consent of ROHM.  

2. The Products may not be disassembled, converted, modified, reproduced or otherwise changed without prior written consent of ROHM.  

3. In no event shall you use in any way whatsoever the Products and the related technical information contained in the Products or this document for any military purposes, including but not limited to, the development of mass-destruction weapons.  

4. The proper names of companies or products described in this document are trademarks or registered trademarks of ROHM, its affiliated companies or third parties.  

# General Precaution  

1. Before you use our Products, you are requested to carefully read this document and fully understand its contents. ROHM shall not be in any way responsible or liable for failure, malfunction or accident arising from the use of any ROHM's Products against warning, caution or note contained in this document.  

2. All information contained in this document is current as of the issuing date and subject to change without any prior notice. Before purchasing or using ROHM's Products, please confirm the latest information with a ROHM sales representative.  

3. The information contained in this document is provided on an "as is" basis and ROHM does not warrant that all information contained in this document is accurate and error-free. ROHM shall not be in any way responsible or liable for any damages, expenses or losses incurred by you or third parties resulting from inaccuracy or errors of or concerning such information.  