#!/bin/sh

rm -rf analysis
mkdir analysis
echo "Analyzing..."
pipenv run prospector rofretta > analysis/prospector
pipenv run pylint rofretta > analysis/pylint
echo "Done."