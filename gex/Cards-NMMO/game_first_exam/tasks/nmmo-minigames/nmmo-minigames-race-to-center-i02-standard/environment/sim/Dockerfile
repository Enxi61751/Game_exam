FROM docker.io/library/python:3.10.19-slim-bookworm@sha256:23f63358922e79a794f71be8f3723c84e5ccca9638af3f74456dc73d6184499e
ENV PYTHONUNBUFFERED=1
RUN apt-get update && apt-get install -y --no-install-recommends gcc libc6-dev bash \
    && rm -rf /var/lib/apt/lists/*
COPY --from=ghcr.io/mll-lab-nu/efe:nmmo-minigames-files-0.1.2@sha256:fa34c71f6bad21386f6124aa4cf5aeea5ad04f4a7e709ad981dc421b64df025f /requirements.txt /native/requirements.txt
RUN pip install --no-cache-dir --no-deps -r /native/requirements.txt
COPY --from=ghcr.io/mll-lab-nu/efe:nmmo-minigames-files-0.1.2@sha256:fa34c71f6bad21386f6124aa4cf5aeea5ad04f4a7e709ad981dc421b64df025f /SOURCE.json /install_native.py /native/
COPY --from=ghcr.io/mll-lab-nu/efe:nmmo-minigames-files-0.1.2@sha256:fa34c71f6bad21386f6124aa4cf5aeea5ad04f4a7e709ad981dc421b64df025f /nmmo-2.1.2.tar.gz /native/nmmo-2.1.2.tar.gz
RUN python /native/install_native.py
COPY --from=ghcr.io/mll-lab-nu/efe:nmmo-minigames-runtime-files-0.1.0@sha256:61e8825c7d0e60ba595c4714165e726b6c1cbd49b0e4ddcd673c8b84d167e78c /server.py /srv/server.py
COPY --from=ghcr.io/mll-lab-nu/efe:nmmo-minigames-runtime-files-0.1.0@sha256:61e8825c7d0e60ba595c4714165e726b6c1cbd49b0e4ddcd673c8b84d167e78c /contracts.py /srv/contracts.py
COPY --from=ghcr.io/mll-lab-nu/efe:nmmo-minigames-runtime-files-0.1.0@sha256:61e8825c7d0e60ba595c4714165e726b6c1cbd49b0e4ddcd673c8b84d167e78c /config_schema.py /srv/config_schema.py
COPY --from=ghcr.io/mll-lab-nu/efe:nmmo-minigames-runtime-files-0.1.0@sha256:61e8825c7d0e60ba595c4714165e726b6c1cbd49b0e4ddcd673c8b84d167e78c /reducers.py /srv/reducers.py
COPY --from=ghcr.io/mll-lab-nu/efe:nmmo-minigames-runtime-files-0.1.0@sha256:61e8825c7d0e60ba595c4714165e726b6c1cbd49b0e4ddcd673c8b84d167e78c /encoding.py /srv/encoding.py
COPY --from=ghcr.io/mll-lab-nu/efe:nmmo-minigames-runtime-files-0.1.0@sha256:61e8825c7d0e60ba595c4714165e726b6c1cbd49b0e4ddcd673c8b84d167e78c /recording.py /srv/recording.py
COPY --from=ghcr.io/mll-lab-nu/efe:nmmo-minigames-files-0.1.2@sha256:fa34c71f6bad21386f6124aa4cf5aeea5ad04f4a7e709ad981dc421b64df025f /adapter.py /srv/adapter.py
COPY --from=ghcr.io/mll-lab-nu/efe:nmmo-minigames-files-0.1.2@sha256:fa34c71f6bad21386f6124aa4cf5aeea5ad04f4a7e709ad981dc421b64df025f /instance_schema.py /srv/instance_schema.py
COPY instance.json /srv/instance.json
WORKDIR /srv
CMD ["python3", "/srv/server.py"]
