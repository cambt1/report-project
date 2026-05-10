#!/bin/bash
#echo 'MySQL 재시작'
#sudo service mysql restart
#sudo service mysql status


echo 'FastAPI 실행'
uvicorn app.main:app --reload