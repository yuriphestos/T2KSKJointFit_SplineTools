import os
import numpy as np
import sys

# Period: "sk4" or "sk5". Usage: python makeConfigs.py sk5. It is the prefix of the MTuple, weight and output file names
period = sys.argv[1] if len(sys.argv) > 1 else "sk4"

def listToString(l):
    string = "["
    for i in range(len(l)):
        string += str(l[i])
        if (i!=len(l)-1):
            string += ","
    string  += "]"
    return string

def replaceText(File,oldText,newText):
    with open(File) as f:
        newText=f.read().replace(oldText,newText)
    with open(File,"w") as f:
        f.write(newText)

def returnXSecBinning(List):
    returnList = []
    for i in range(List[2]+1):
        returnList.append(i*(List[1]/List[2])+List[0])
    return returnList

OriginalFileName = "atm_xsecresponse_config_template.toml"

logmom_10_2p0 =    100.0
logmom_10_2p2 =    158.489319
logmom_10_2p4 =    251.2
logmom_10_2p6 =    398.1
logmom_10_2p8 =    631.0
logmom_10_3p0 =   1000.
logmom_10_3p1238516 = 1330.
logmom_10_3p2 =   1585.
logmom_10_3p4 =   2512.
logmom_10_3p7 =   5012.
logmom_10_4p0 =  10000.
logmom_10_5p0 = 100000.
logmom_10_8p0 = 100000000.

lepmom_subGev = [logmom_10_2p0,logmom_10_2p4,logmom_10_2p6,logmom_10_2p8,logmom_10_3p0,logmom_10_3p2]
lepmom_subGev_pi0 = [logmom_10_2p0,logmom_10_2p2,logmom_10_2p4,logmom_10_2p6,logmom_10_2p8,logmom_10_3p2]

lepmom_multiGeV_1 = [              logmom_10_3p0,              logmom_10_3p4,logmom_10_3p7,logmom_10_4p0,logmom_10_5p0]
lepmom_multiGeV_2 = [              logmom_10_3p0,              logmom_10_3p4,                            logmom_10_5p0]
lepmom_multiGeV_3 = [              logmom_10_3p0,              logmom_10_3p4,logmom_10_3p7,              logmom_10_5p0]
lepmom_multiGeV_4 = [logmom_10_2p0,logmom_10_3p1238516,        logmom_10_3p4,logmom_10_3p7,              logmom_10_5p0]
lepmom_multiGeV_5 = [logmom_10_2p0,                            logmom_10_3p4,                            logmom_10_5p0]
lepmom_multiGeV_6 = [                                          logmom_10_3p4,logmom_10_3p7,              logmom_10_5p0]
lepmom_multiGeV_7 = [                            logmom_10_3p2,logmom_10_3p4,logmom_10_3p7,              logmom_10_8p0]
lepmom_All = [logmom_10_2p0,logmom_10_8p0]

costheta_100 = np.round(np.linspace(-1.0,1.001,100),3)
lepmom_100 = np.logspace(2.0,5.0,100)

costheta_10 = [round((x*0.2-1.0),2) for x in range(11)]
costheta_10[-1] += 1e-3

costheta_10_Upmu = [round((x*0.1-1.0),2) for x in range(11)]
costheta_10_Upmu[-1] += 1e-3

costheta_1 = [-1.0,1.0]
costheta_1[-1] += 1e-3

ETrue_XsecBinning_1 = [0.0,0.4,1.785002,3.0,4.801501,7.316889,10.0,17.94919,100.,1000.,100000.]

BinningOpt     = [4     ,4     ,4     ,4     ,4     ,4     ,4     ,4     ,4     ,4     ,4     ,4     ,4     ,4     ,4      ,4      ,4      ,4      ,4      ]
SampleDetID    = [192   ,192   ,192   ,192   ,192   ,192   ,192   ,768   ,768   ,768   ,768   ,768   ,768   ,768   ,1024   ,1024   ,2048   ,2048   ,2048   ]
#WhichDetObj    = [1     ,1     ,1     ,1     ,1     ,1     ,1     ,3     ,3     ,3     ,3     ,3     ,3     ,3     ,3      ,3      ,3      ,3      ,3      ]
#WhichDetObj    = [3     ,3     ,3     ,3     ,3     ,3     ,3     ,3     ,3     ,3     ,3     ,3     ,3     ,3     ,3      ,3      ,3      ,3      ,3      ]
WhichDetObj    = [4     ,4     ,4     ,4     ,4     ,4     ,4     ,4     ,4     ,4     ,4     ,4     ,4     ,4     ,4      ,4      ,4      ,4      ,4      ]
SKLIKELIHOODID = [-1    ,-1    ,-1    ,-1    ,-1    ,-1    ,-1    ,-1    ,-1    ,-1    ,-1    ,-1    ,-1    ,-1    ,-1     ,-1     ,-1     ,-1     ,-1     ]
IsFiTQun       = ["true","true","true","true","true","true","true","true","true","true","true","true","true","true","false","false","false","false","false"]

sampleNames = ["SubGeV-elike-0dcy","SubGeV-elike-1dcy","SubGeV-SingleRing-pi0like","SubGeV-mulike-0dcy","SubGeV-mulike-1dcy","SubGeV-mulike-2dcy","SubGeV-pi0like","MultiGeV-elike-nue","MultiGeV-elike-nuebar","MultiGeV-mulike","MultiRing-elike-nue","MultiRing-elike-nuebar","MultiRing-mulike","MultiRingOther-1","PCStop","PCThru","UpStop-mu","UpThruNonShower-mu","UpThruShower-mu"]

sampleBinning = [[lepmom_subGev,costheta_10],     #SubGeV_elike_0dcy
                 [lepmom_subGev,costheta_1],      #SubGeV_elike_1dcy
                 [lepmom_subGev_pi0,costheta_1],      #SubGeV_SingleRing_pi0like
                 [lepmom_subGev,costheta_10],     #SubGeV_mulike_0dcy
                 [lepmom_subGev,costheta_10],     #SubGeV_mulike_1dcy
                 [lepmom_subGev,costheta_1],      #SubGeV_mulike_2dcy
                 [lepmom_subGev_pi0,costheta_1],      #SubGeV_pi0like
                 [lepmom_multiGeV_1,costheta_10], #MultiGeV_elike_nue
                 [lepmom_multiGeV_1,costheta_10], #MultiGeV_elike_nuebar
                 [lepmom_multiGeV_2,costheta_10], #MultiGeV_mulike
                 [lepmom_multiGeV_3,costheta_10], #MultiRing_elike_nue
                 [lepmom_multiGeV_3,costheta_10], #MultiRing_elike_nuebar
                 [lepmom_multiGeV_4,costheta_10], #MultiRing_mulike
                 [lepmom_multiGeV_1,costheta_10], #MultiRingOther_1
                 [lepmom_multiGeV_5,costheta_10], #PCStop
                 [lepmom_multiGeV_4,costheta_10], #PCThru
                 [lepmom_multiGeV_7,costheta_10_Upmu], #UpStop_mu
                 [lepmom_All,costheta_10_Upmu],        #UpThruNonShower_mu
                 [lepmom_All,costheta_10_Upmu]]        #UpThruShower_mu

ETrue_XsecBinning = [ETrue_XsecBinning_1, #SubGeV_elike_0dcy
                     ETrue_XsecBinning_1, #SubGeV_elike_1dcy
                     ETrue_XsecBinning_1, #SubGeV_SingleRing_pi0like
                     ETrue_XsecBinning_1, #SubGeV_mulike_0dcy
                     ETrue_XsecBinning_1, #SubGeV_mulike_1dcy
                     ETrue_XsecBinning_1, #SubGeV_mulike_2dcy
                     ETrue_XsecBinning_1, #SubGeV_pi0like
                     ETrue_XsecBinning_1, #MultiGeV_elike_nue
                     ETrue_XsecBinning_1, #MultiGeV_elike_nuebar
                     ETrue_XsecBinning_1, #MultiGeV_mulike
                     ETrue_XsecBinning_1, #MultiRing_elike_nue
                     ETrue_XsecBinning_1, #MultiRing_elike_nuebar
                     ETrue_XsecBinning_1, #MultiRing_mulike
                     ETrue_XsecBinning_1, #MultiRingOther_1
                     ETrue_XsecBinning_1, #PCStop
                     ETrue_XsecBinning_1, #PCThru
                     ETrue_XsecBinning_1, #UpStop_mu
                     ETrue_XsecBinning_1, #UpThruNonShower_mu
                     ETrue_XsecBinning_1] #UpThruShower_mu


Overflow = 100.
LepMom_XsecBinning = [None]*len(ETrue_XsecBinning)

for i in range(len(sampleBinning)):
    LepMom_XsecBinning[i] = [sampleBinning[i][0][0]-Overflow]+sampleBinning[i][0]+[sampleBinning[i][0][-1]+Overflow]
    #LepMom_XsecBinning[i] = sampleBinning[i][0]

RecoCZ_XsecBinning = [costheta_10, #SubGeV_elike_0dcy
                      costheta_10, #SubGeV_elike_1dcy
                      costheta_10, #SubGeV_SingleRing_pi0like
                      costheta_10, #SubGeV_mulike_0dcy
                      costheta_10, #SubGeV_mulike_1dcy
                      costheta_10, #SubGeV_mulike_2dcy
                      costheta_10, #SubGeV_pi0like
                      costheta_10, #MultiGeV_elike_nue
                      costheta_10, #MultiGeV_elike_nuebar
                      costheta_10, #MultiGeV_mulike
                      costheta_10, #MultiRing_elike_nue
                      costheta_10, #MultiRing_elike_nuebar
                      costheta_10, #MultiRing_mulike
                      costheta_10, #MultiRingOther_1
                      costheta_10, #PCStop
                      costheta_10, #PCThru
                      costheta_10_Upmu, #UpStop_mu
                      costheta_10_Upmu, #UpThruNonShower_mu
                      costheta_10_Upmu] #UpThruShower_mu


nSamples = len(sampleNames)

for i in range(nSamples):
    Sample = i+1
    if Sample == 3:
        continue

    print(sampleNames[i])
    for j in range(1, 12+1):
        print("Channel: {}/12".format(j))

        newFileName = "AtmSample_"+str(Sample)+"_"+str(j)+".toml"
        CPString = "cp "+OriginalFileName+" "+newFileName
        os.system(CPString)

        outputFileName = "output/"+period+"_fcmc_tau_pcmc_ummc_fQv4r0_sf_minituple_500yr_Sample"+str(Sample)+"_Channel"+str(j)+"_XsecResponse_Splines.root"
        weightFileName = "weights/"+period+"_Weight"+str(Sample)+"_"+str(j)+".root"
        mtupleFileName = "mtuples/"+period+"_fcmc_tau_pcmc_ummc_fQv4r0_sf_minituple_500yr_Sample"+str(Sample)+"_Channel"+str(j)+".root"

        replaceText(newFileName,"SAMPLENUM",str(Sample))
        replaceText(newFileName,"SAMPLENAME",sampleNames[i])
        replaceText(newFileName,"MTUPLENAME",mtupleFileName)
        replaceText(newFileName,"OUTPUTNAME",outputFileName)
        replaceText(newFileName,"WEIGHTNAME",weightFileName)


        replaceText(newFileName,"LEPMOMXSECBINSBASE",listToString(LepMom_XsecBinning[i]))
        # replaceText(newFileName,"TRUENUENERGYXSECBINSBASE",listToString(ETrue_XsecBinning[i]))
        replaceText(newFileName,"COSTHETARECOXSECBINSBASE",listToString(RecoCZ_XsecBinning[i]))
