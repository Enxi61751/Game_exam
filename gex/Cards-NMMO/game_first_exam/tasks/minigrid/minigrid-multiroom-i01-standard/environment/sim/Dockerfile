FROM docker.io/library/python:3.12.10-slim-bookworm@sha256:fd95fa221297a88e1cf49c55ec1828edd7c5a428187e67b5d1805692d11588db
ENV PYTHONUNBUFFERED=1 SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy
COPY --from=ghcr.io/mll-lab-nu/efe:minigrid-adapter-files-0.4.0@sha256:6758b2d54b158359d74b167728f0261eb43b61b5c64913bbc0c9c6d24a5f6523 /requirements-v2.txt /srv/requirements.txt
RUN pip install --no-cache-dir --no-deps -r /srv/requirements.txt
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.8.0@sha256:61e8825c7d0e60ba595c4714165e726b6c1cbd49b0e4ddcd673c8b84d167e78c /server.py /srv/server.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.8.0@sha256:61e8825c7d0e60ba595c4714165e726b6c1cbd49b0e4ddcd673c8b84d167e78c /reducers.py /srv/reducers.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.8.0@sha256:61e8825c7d0e60ba595c4714165e726b6c1cbd49b0e4ddcd673c8b84d167e78c /config_schema.py /srv/config_schema.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.8.0@sha256:61e8825c7d0e60ba595c4714165e726b6c1cbd49b0e4ddcd673c8b84d167e78c /contracts.py /srv/contracts.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.8.0@sha256:61e8825c7d0e60ba595c4714165e726b6c1cbd49b0e4ddcd673c8b84d167e78c /encoding.py /srv/encoding.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.8.0@sha256:61e8825c7d0e60ba595c4714165e726b6c1cbd49b0e4ddcd673c8b84d167e78c /recording.py /srv/recording.py
COPY --from=ghcr.io/mll-lab-nu/efe:minigrid-adapter-files-0.4.0@sha256:6758b2d54b158359d74b167728f0261eb43b61b5c64913bbc0c9c6d24a5f6523 /adapter.py /srv/adapter.py
COPY --from=ghcr.io/mll-lab-nu/efe:minigrid-adapter-files-0.4.0@sha256:6758b2d54b158359d74b167728f0261eb43b61b5c64913bbc0c9c6d24a5f6523 /instance_schema.py /srv/instance_schema.py
COPY instance.json /srv/instance.json
WORKDIR /srv
CMD ["python3", "/srv/server.py"]

