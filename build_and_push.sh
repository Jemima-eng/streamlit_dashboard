#!/bin/bash

DOCKER_USER="jemimaekenyam"
IMAGE_NAME="data-apps"
v_TAG="JEv1.3"

docker build -t "$DOCKER_USER/$IMAGE_NAME:$v_TAG" .

docker push "$DOCKER_USER/$IMAGE_NAME:$v_TAG"
