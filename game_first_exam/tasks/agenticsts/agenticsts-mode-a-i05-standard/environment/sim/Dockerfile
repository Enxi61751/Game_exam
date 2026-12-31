FROM docker.io/library/python:3.12.10-slim-bookworm@sha256:fd95fa221297a88e1cf49c55ec1828edd7c5a428187e67b5d1805692d11588db
ENV PYTHONUNBUFFERED=1
COPY --from=ghcr.io/mll-lab-nu/efe:agenticsts-files-0.1.7@sha256:3d4c6eda576f9e5934a22d34693ee44fd16241e4dffff847d9fd5ee32ce21beb /requirements.txt /srv/requirements.txt
RUN pip install --no-cache-dir --no-deps -r /srv/requirements.txt
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.9.0@sha256:f6fdd403989c437551d79562139f8011a777e5ac96473c7e6053960684f320eb /server.py /srv/server.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.9.0@sha256:f6fdd403989c437551d79562139f8011a777e5ac96473c7e6053960684f320eb /reducers.py /srv/reducers.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.9.0@sha256:f6fdd403989c437551d79562139f8011a777e5ac96473c7e6053960684f320eb /config_schema.py /srv/config_schema.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.9.0@sha256:f6fdd403989c437551d79562139f8011a777e5ac96473c7e6053960684f320eb /contracts.py /srv/contracts.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.9.0@sha256:f6fdd403989c437551d79562139f8011a777e5ac96473c7e6053960684f320eb /encoding.py /srv/encoding.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.9.0@sha256:f6fdd403989c437551d79562139f8011a777e5ac96473c7e6053960684f320eb /recording.py /srv/recording.py
COPY --from=ghcr.io/mll-lab-nu/efe:agenticsts-files-0.1.7@sha256:3d4c6eda576f9e5934a22d34693ee44fd16241e4dffff847d9fd5ee32ce21beb /adapter.py /srv/adapter.py
COPY --from=ghcr.io/mll-lab-nu/efe:agenticsts-files-0.1.7@sha256:3d4c6eda576f9e5934a22d34693ee44fd16241e4dffff847d9fd5ee32ce21beb /instance_schema.py /srv/instance_schema.py
COPY --from=ghcr.io/mll-lab-nu/efe:agenticsts-files-0.1.7@sha256:3d4c6eda576f9e5934a22d34693ee44fd16241e4dffff847d9fd5ee32ce21beb /sts_context.py /srv/sts_context.py
COPY --from=ghcr.io/mll-lab-nu/efe:agenticsts-files-0.1.7@sha256:3d4c6eda576f9e5934a22d34693ee44fd16241e4dffff847d9fd5ee32ce21beb /assets/ /srv/assets/
COPY --from=ghcr.io/mll-lab-nu/efe:agenticsts-files-0.1.7@sha256:3d4c6eda576f9e5934a22d34693ee44fd16241e4dffff847d9fd5ee32ce21beb /native_transport.py /srv/native_transport.py
COPY instance.json /srv/instance.json
WORKDIR /srv
CMD ["python3", "/srv/native_transport.py", "--sidecar"]
