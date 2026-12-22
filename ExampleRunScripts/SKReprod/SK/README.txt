# BatchRunSerial.sh

Runs the event by event weight generation step SKGenWeights, and the spline generation step MakeXsecSplines, in serial, one file at a time.
This is mostly to test your setup for a few files locally.
On a decent CPU, for one SK period, can run everything in < 24 hours, however, if you're patient.
Could also be easily optimized to run files in parallel with some multithreading if you really want to avoid using a better cluster setup.

# submit.sh
Can submit them as a job on compute canada, specifically trillium, a CPU cluster.
Each file pipeline will be a different job.
Can run a period in about an hour.

# Notes from the SK4 and SK5 runs of December 2026

- Configs/makeConfigs.py takes the period: 'python makeConfigs.py sk5'. Without it the period is sk4.
- SKGenWeights stops on one Up-mu event: Sample18 Channel8 and Channel11 in SK4, Channel2 and Channel5 in SK5. Give it the MTuple in which that record is marked, see flag_cx_records.C in T2KSKJointFit_MTupleTools.
- MakeXsecSplines fails on MTuples without events. MaCh3 has no spline files for those either.
- SKGenWeights can print 'Aborted (core dumped)' after it has written a complete weight file. The splines made from that file are right.
- MakeXsecSplines prints six lines 'unknown branch' and carries on.
- PostGeneration/SKSamples/RenameSplines_HighEnergy.C is for samples 8 to 19 and takes the period too.