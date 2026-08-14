# BatchRunSerial.sh

Runs the event by event weight generation step SKGenWeights, and the spline generation step MakeXsecSplines, in serial, one file at a time.
This is mostly to test your setup for a few files locally.
On a decent CPU, for one SK period, can run everything in < 24 hours, however, if you're patient.
Could also be easily optimized to run files in parallel with some multithreading if you really want to avoid using a better cluster setup.

# submit.sh
Can submit them as a job on compute canada, specifically trillium, a CPU cluster.
Each file pipeline will be a different job.
Can run a period in about an hour.
