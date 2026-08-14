#! /bin/bash

for f in Configs/AtmSample_*.toml; do
  echo "Running ${f}..."

  MTupleFile="$(grep -E '^\s*mtuplefile\s*=' ${f} | cut -d= -f2- | xargs)"
  WtFile="$(grep -E '^\s*weightfile\s*=' ${f} | cut -d= -f2- | xargs)"

  SKGenWeights -s ${MTupleFile} -o ${WtFile} -c "${OAGENWEIGHTSROOT}/../../app/Configs/2024/SK_OA2024_Config.toml"

  MakeXsecSplines "$f"
done

