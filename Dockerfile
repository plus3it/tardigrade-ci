# syntax=docker/dockerfile:1

FROM golang:1.27-bookworm AS golang

FROM debian:bookworm-slim@sha256:8fc23199a66929a35c183c2592c022cd5a99f07fd512fc0e1b9cee4b7329fe2c

ARG PROJECT_NAME=tardigrade-ci

ENV USER=${PROJECT_NAME}
ENV USER_UID=1001
ENV USER_GID=${USER_UID}

# Things to do as root
USER root

RUN apt-get update -y && apt-get install -y \
    ca-certificates \
    curl \
    git \
    jq \
    libicu72 \
    libssl3 \
    make \
    unzip \
    vim \
    xz-utils \
    && touch /.dockerenv \
    && rm -rf /var/lib/apt/lists/*

RUN addgroup --gid ${USER_GID} ${USER} \
    && adduser --disabled-password --gecos '' --uid ${USER_UID} --gid ${USER_GID} ${USER}

COPY --from=golang /usr/local/go/ /usr/local/go/
COPY --chown=${USER}:${USER} --from=golang /go/ /go/
COPY --chown=${USER}:${USER} . /${PROJECT_NAME}
COPY entrypoint.sh /usr/local/bin/entrypoint.sh

# Things to do as $USER
USER ${USER}

ENV PIP_NO_CACHE_DIR=1
ENV UV_NO_CACHE=1

ENV HOME="/home/${USER}"
ENV VIRTUAL_ENV=${HOME}/.venv
ENV PATH="${VIRTUAL_ENV}/bin:${HOME}/.local/bin:${HOME}/bin:/go/bin:/usr/local/go/bin:${PATH}"

ENV GOPATH=/go
ENV TF_PLUGIN_CACHE_DIR=${HOME}/.terraform.d/plugin-cache

RUN mkdir -p "$TF_PLUGIN_CACHE_DIR"

RUN git config --global --add safe.directory /workdir \
    && git config --global --add safe.directory /${PROJECT_NAME}

RUN --mount=type=secret,id=GITHUB_ACCESS_TOKEN,mode=0400,uid=${USER_UID},gid=${USER_GID} \
    GITHUB_ACCESS_TOKEN="$(cat /run/secrets/GITHUB_ACCESS_TOKEN)" \
    make -C /${PROJECT_NAME} install/build

RUN python --version \
    && python3 --version \
    && python3.12 --version \
    && python3.13 --version \
    && python3.14 --version

WORKDIR /${PROJECT_NAME}
ENTRYPOINT ["entrypoint.sh"]
