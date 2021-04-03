#!/bin/sh


#prospector src/
export PYTHONPATH=$(pwd)/src
echo $PYTHONPATH
python3 -m pytest

