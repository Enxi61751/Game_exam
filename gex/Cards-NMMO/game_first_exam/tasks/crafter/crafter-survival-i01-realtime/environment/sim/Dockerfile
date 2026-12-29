FROM docker.io/library/python:3.12.10-slim-bookworm@sha256:fd95fa221297a88e1cf49c55ec1828edd7c5a428187e67b5d1805692d11588db
ENV PYTHONUNBUFFERED=1 SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy
COPY --from=ghcr.io/mll-lab-nu/efe:crafter-files-0.4.0@sha256:33828bd8d621bcfe7486a8d717d53272a1bbe2115f5c9a8f52fd608afa8c5cab /requirements.txt /srv/requirements.txt
RUN pip install --no-cache-dir --no-deps -r /srv/requirements.txt
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.8.0@sha256:61e8825c7d0e60ba595c4714165e726b6c1cbd49b0e4ddcd673c8b84d167e78c /server.py /srv/server.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.8.0@sha256:61e8825c7d0e60ba595c4714165e726b6c1cbd49b0e4ddcd673c8b84d167e78c /reducers.py /srv/reducers.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.8.0@sha256:61e8825c7d0e60ba595c4714165e726b6c1cbd49b0e4ddcd673c8b84d167e78c /config_schema.py /srv/config_schema.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.8.0@sha256:61e8825c7d0e60ba595c4714165e726b6c1cbd49b0e4ddcd673c8b84d167e78c /contracts.py /srv/contracts.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.8.0@sha256:61e8825c7d0e60ba595c4714165e726b6c1cbd49b0e4ddcd673c8b84d167e78c /encoding.py /srv/encoding.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.8.0@sha256:61e8825c7d0e60ba595c4714165e726b6c1cbd49b0e4ddcd673c8b84d167e78c /recording.py /srv/recording.py
COPY --from=ghcr.io/mll-lab-nu/efe:crafter-files-0.4.0@sha256:33828bd8d621bcfe7486a8d717d53272a1bbe2115f5c9a8f52fd608afa8c5cab /adapter.py /srv/adapter.py
COPY --from=ghcr.io/mll-lab-nu/efe:crafter-files-0.4.0@sha256:33828bd8d621bcfe7486a8d717d53272a1bbe2115f5c9a8f52fd608afa8c5cab /instance_schema.py /srv/instance_schema.py
COPY instance.json /srv/instance.json
WORKDIR /srv

COPY --from=ghcr.io/mll-lab-nu/efe:game-modes-files-0.2.0@sha256:f04281f547b3889635e456088ab2ef9d7821bdece0acac9cae3762965e66e615 /realtime_server.py /srv/realtime_server.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-modes-files-0.2.0@sha256:f04281f547b3889635e456088ab2ef9d7821bdece0acac9cae3762965e66e615 /mode_config.py /srv/mode_config.py
COPY mode.json /srv/mode.json
CMD ["python3", "/srv/realtime_server.py"]

