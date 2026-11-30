<Qucs Schematic 26.1.1>
<Properties>
  <View=-522,85,3571,1979,0.602766,1131,345>
  <Grid=10,10,1>
  <DataSet=lna_new.dat>
  <DataDisplay=lna_new.dpl>
  <OpenDisplay=0>
  <Script=lna_new.m>
  <RunScript=0>
  <showFrame=0>
  <FrameText0=Title>
  <FrameText1=Drawn By:>
  <FrameText2=Date:>
  <FrameText3=Revision:>
</Properties>
<Symbol>
</Symbol>
<Components>
  <C C1 1 -230 650 -26 17 0 0 "300 fF" 1 "" 0 "neutral" 0>
  <GND * 1 -150 730 0 0 0 0>
  <L L2 1 20 710 10 -26 0 1 "100 pH" 1 "" 0>
  <GND * 1 40 440 0 0 0 0>
  <GND * 1 -80 440 0 0 0 0>
  <L L3 1 240 180 -26 10 0 0 "10 nH" 1 "" 0>
  <GND * 1 460 270 0 0 0 0>
  <GND * 1 570 240 0 0 0 0>
  <GND * 1 20 990 0 0 0 0>
  <GND * 1 -360 720 0 0 0 0>
  <GND * 1 -500 990 0 0 0 0>
  <GND * 1 130 700 0 0 0 0>
  <GND * 1 -370 960 0 0 0 0>
  <SpiceLib SpiceLib1 1 1600 260 -14 16 0 0 "/foss/pdks/ihp-sg13g2/libs.tech/ngspice/models/cornerHBT.lib" 1 "hbt_typ" 1>
  <SpicePar SpicePar1 1 1610 150 -29 16 0 0 "vbic_cje=1.0 vbic_cjc=1.0 vbic_cjcp=1.0 vbic_is=1.0 vbic_ibei=1.0 vbic_re=1.0 vbic_rcx=1.0 vbic_rbx=1.0 vbic_tf=1.0 sgp_mpa_cje=1.0 sgp_mpa_cjc=1.0 sgp_mpa_is=1.0 sgp_mpa_bf=1.0 sgp_mpa_re=1.0 sgp_mpa_rb=1.0 sgp_mpa_rc=1.0" 1>
  <Pac P1 1 -360 690 18 -26 0 1 "1" 1 "50 Ohm" 1 "0 dBm" 0 "1 MHz" 0 "26.85" 0 "true" 0 "false" 0>
  <Pac P2 1 570 210 18 -26 0 1 "2" 1 "50 Ohm" 1 "0 dBm" 0 "1 MHz" 0 "26.85" 0 "true" 0 "false" 0>
  <Lib npn13G3 1 -370 930 -82 15 1 2 "/headless/QucsWorkspace/user_lib/IHP_PDK_nonlinear_components" 0 "npn13G2" 0 "1" 1>
  <Lib npn13G2 1 130 640 10 15 0 0 "/headless/QucsWorkspace/user_lib/IHP_PDK_nonlinear_components" 0 "npn13G2" 0 "8" 1>
  <Lib npn13G1 1 130 330 10 15 0 0 "/headless/QucsWorkspace/user_lib/IHP_PDK_nonlinear_components" 0 "npn13G2" 0 "8" 1>
  <C C2 1 -150 700 17 -26 0 1 "38 fF" 1 "" 0 "neutral" 0>
  <R R1 1 -370 850 15 -26 0 1 "2.5 kOhm" 1 "26.85" 0 "0.0" 0 "0.0" 0 "26.85" 0 "US" 0>
  <R R3 1 -80 390 15 -26 0 1 "13 kOhm" 1 "26.85" 0 "0.0" 0 "0.0" 0 "26.85" 0 "US" 0>
  <R R2 1 -80 270 15 -26 0 1 "3 kOhm" 1 "26.85" 0 "0.0" 0 "0.0" 0 "26.85" 0 "US" 0>
  <C C3 1 40 390 17 -26 0 1 "72 fF" 1 "" 0 "neutral" 0>
  <C C5 1 20 960 17 -26 0 1 "200 fF" 1 "" 0 "neutral" 0>
  <C C6 1 460 240 17 -26 0 1 "31 fF" 1 "" 0 "neutral" 0>
  <L L1 1 -70 650 -26 10 0 0 "42 pH" 1 "" 0>
  <L L4 1 340 180 -26 10 0 0 "117 pH" 1 "" 0>
  <Vdc V1 1 -500 850 18 -26 0 1 "2.5 V" 1>
  <.SP SP1 1 1590 390 0 50 0 0 "log" 1 "110 GHz" 1 "170 GHz" 1 "400" 1 "yes" 0 "1" 0 "2" 0 "yes" 0 "yes" 0>
  <NutmegEq NutmegEq1 1 1630 590 -31 16 0 0 "ALL" 1 "dBS21=dB(s_2_1)" 1 "dBS11=dB(s_1_1)" 1 "dBS22=dB(s_2_2)" 1 "NF=nf" 1 "NFmin=nfmin" 1 "Delta=s_1_1*s_2_2 - s_1_2*s_2_1" 1 "mu=(1 - mag(s_1_1)^2) / (mag(s_2_2 -conj(s_1_1)*Delta) + mag(s_1_2*s_2_1))" 1 "mu_prime=(1 - mag(s_2_2)^2) / (mag(s_1_1 - conj(s_2_2)*Delta) + mag(s_1_2*s_2_1))" 1 "k=(1 - mag(s_1_1)^2 - mag(s_2_2)^2 + mag(Delta)^2) / (2*mag(s_1_2*s_2_1))" 1 "Gmax_lin=mag(s_2_1/s_1_2) * (k - sqrt(k^2 - 1))" 1 "Gmax_dB=10*log10(Gmax_lin)" 1>
</Components>
<Wires>
  <-150 650 -100 650 "" 0 0 0 "">
  <-150 650 -150 670 "" 0 0 0 "">
  <-200 650 -150 650 "" 0 0 0 "">
  <-40 650 20 650 "" 0 0 0 "">
  <20 650 20 680 "" 0 0 0 "">
  <20 740 20 930 "" 0 0 0 "">
  <-80 330 -80 360 "" 0 0 0 "">
  <-80 330 40 330 "" 0 0 0 "">
  <40 330 40 360 "" 0 0 0 "">
  <-80 300 -80 330 "" 0 0 0 "">
  <-80 420 -80 440 "" 0 0 0 "">
  <40 420 40 440 "" 0 0 0 "">
  <270 180 290 180 "" 0 0 0 "">
  <370 180 460 180 "" 0 0 0 "">
  <460 180 460 210 "" 0 0 0 "">
  <460 180 570 180 "" 0 0 0 "">
  <-80 180 -80 240 "" 0 0 0 "">
  <-80 180 210 180 "" 0 0 0 "">
  <-360 650 -260 650 "" 0 0 0 "">
  <-360 650 -360 660 "" 0 0 0 "">
  <-500 780 -370 780 "" 0 0 0 "">
  <-370 780 -370 820 "" 0 0 0 "">
  <-500 780 -500 820 "" 0 0 0 "">
  <130 360 130 610 "" 0 0 0 "">
  <20 640 100 640 "" 0 0 0 "">
  <20 640 20 650 "" 0 0 0 "">
  <40 330 100 330 "" 0 0 0 "">
  <130 670 130 700 "" 0 0 0 "">
  <130 300 290 300 "" 0 0 0 "">
  <290 180 310 180 "" 0 0 0 "">
  <290 180 290 300 "" 0 0 0 "">
  <-500 880 -500 990 "" 0 0 0 "">
  <-370 880 -370 900 "" 0 0 0 "">
  <-500 180 -80 180 "" 0 0 0 "">
  <-500 180 -500 780 "" 0 0 0 "">
  <-340 930 20 930 "" 0 0 0 "">
  <-370 900 -340 900 "" 0 0 0 "">
  <-340 900 -340 930 "" 0 0 0 "">
</Wires>
<Diagrams>
  <Rect 850 310 240 160 3 #c0c0c0 1 00 1 0 0.2 1 1 -0.1 0.5 1.1 1 -0.1 0.5 1.1 315 0 225 1 0 0 "" "" "">
	<"ngspice/ac.dbs21" #0000ff 1 3 0 0 0>
  </Rect>
  <Rect 860 780 240 160 3 #c0c0c0 1 00 1 0 0.2 1 1 -0.1 0.5 1.1 1 -0.1 0.5 1.1 315 0 225 1 0 0 "" "" "">
	<"ngspice/ac.dbs11" #0000ff 1 3 0 0 0>
  </Rect>
  <Rect 850 540 240 160 3 #c0c0c0 1 00 1 1.1e+11 2e+10 1.7e+11 1 -20 10 0 1 -1 1 1 315 0 225 1 0 0 "" "" "">
	<"ngspice/ac.dbs22" #0000ff 1 3 0 0 0>
  </Rect>
  <Rect 840 1320 240 160 3 #c0c0c0 1 00 1 0 0.2 1 1 -0.1 0.5 1.1 1 -0.1 0.5 1.1 315 0 225 1 0 0 "" "" "">
	<"ngspice/ac.nf" #0000ff 1 3 0 0 0>
	<"ngspice/ac.nfmin" #ff0000 1 3 0 0 0>
	<"ngspice/ac.mu" #ff00ff 1 3 0 0 0>
	<"ngspice/ac.mu_prime" #00ff00 1 3 0 0 0>
  </Rect>
  <Rect 1170 1320 240 160 3 #c0c0c0 1 00 1 0 0.2 1 1 -0.1 0.5 1.1 1 -0.1 0.5 1.1 315 0 225 1 0 0 "" "" "">
	<"ngspice/ac.gmax_db" #0000ff 1 3 0 0 0>
  </Rect>
  <Rect 840 1030 240 160 3 #c0c0c0 1 00 1 0 0.2 1 1 -0.1 0.5 1.1 1 -0.1 0.5 1.1 315 0 225 1 0 0 "" "" "">
	<"ngspice/ac.nf" #0000ff 1 3 0 0 0>
	<"ngspice/ac.nfmin" #ff0000 1 3 0 0 0>
  </Rect>
  <Rect 1680 1320 240 160 3 #c0c0c0 1 00 1 0 0.2 1 1 -0.1 0.5 1.1 1 -0.1 0.5 1.1 315 0 225 1 0 0 "" "" "">
	<"ngspice/ac.mu_prime" #0000ff 1 3 0 0 0>
	<"ngspice/ac.mu" #ff0000 1 3 0 0 0>
  </Rect>
</Diagrams>
<Paintings>
</Paintings>
