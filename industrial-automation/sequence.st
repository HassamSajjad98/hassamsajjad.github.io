(* Educational IEC 61131-3 ST sketch, not compiled or safety-rated.
   Inputs are simulated zone occupancy and external safety permissive.
   A real system requires independent safety design and validated drives. *)
PROGRAM DryingDemo
VAR
 StartCmd, StopCmd, ResetCmd, SafetyOK, DriveFault : BOOL;
 ZoneOccupied : ARRAY[1..3] OF BOOL;
 SpeedCmd : ARRAY[1..3] OF REAL;
 ConveyorRun, FaultLatched, Running : BOOL;
 i : INT;
END_VAR
IF DriveFault OR NOT SafetyOK THEN
 FaultLatched := TRUE; Running := FALSE;
END_IF;
IF ResetCmd AND SafetyOK AND NOT DriveFault THEN
 FaultLatched := FALSE; Running := FALSE;
ELSIF StopCmd OR FaultLatched THEN
 Running := FALSE;
ELSIF StartCmd AND SafetyOK THEN
 Running := TRUE;
END_IF;
ConveyorRun := Running AND SafetyOK AND NOT FaultLatched;
FOR i := 1 TO 3 DO
 IF NOT ConveyorRun THEN SpeedCmd[i] := 0.0;
 ELSIF ZoneOccupied[i] THEN SpeedCmd[i] := 90.0;
 ELSE SpeedCmd[i] := 50.0;
 END_IF;
END_FOR;
END_PROGRAM
