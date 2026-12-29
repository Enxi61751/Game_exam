FROM docker.io/library/python:3.12.10-slim-bookworm@sha256:fd95fa221297a88e1cf49c55ec1828edd7c5a428187e67b5d1805692d11588db
ENV PYTHONUNBUFFERED=1
COPY --from=ghcr.io/mll-lab-nu/efe:agenticsts-files-0.1.5@sha256:84f1bcb177f368ec647547952b9ed7411cf0291b9ccd2df664f6aa913e98346b /requirements.txt /srv/requirements.txt
RUN pip install --no-cache-dir --no-deps -r /srv/requirements.txt
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.6.1@sha256:02b6731c012cb5fa29c7f074afcbae95dbb57f03982d2675c60136ca6f22c0d0 /server.py /srv/server.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.6.1@sha256:02b6731c012cb5fa29c7f074afcbae95dbb57f03982d2675c60136ca6f22c0d0 /reducers.py /srv/reducers.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.6.1@sha256:02b6731c012cb5fa29c7f074afcbae95dbb57f03982d2675c60136ca6f22c0d0 /config_schema.py /srv/config_schema.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.6.1@sha256:02b6731c012cb5fa29c7f074afcbae95dbb57f03982d2675c60136ca6f22c0d0 /contracts.py /srv/contracts.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.6.1@sha256:02b6731c012cb5fa29c7f074afcbae95dbb57f03982d2675c60136ca6f22c0d0 /encoding.py /srv/encoding.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.6.1@sha256:02b6731c012cb5fa29c7f074afcbae95dbb57f03982d2675c60136ca6f22c0d0 /recording.py /srv/recording.py
COPY --from=ghcr.io/mll-lab-nu/efe:agenticsts-files-0.1.5@sha256:84f1bcb177f368ec647547952b9ed7411cf0291b9ccd2df664f6aa913e98346b /adapter.py /srv/adapter.py
COPY --from=ghcr.io/mll-lab-nu/efe:agenticsts-files-0.1.5@sha256:84f1bcb177f368ec647547952b9ed7411cf0291b9ccd2df664f6aa913e98346b /instance_schema.py /srv/instance_schema.py
COPY --from=ghcr.io/mll-lab-nu/efe:agenticsts-files-0.1.5@sha256:84f1bcb177f368ec647547952b9ed7411cf0291b9ccd2df664f6aa913e98346b /sts_context.py /srv/sts_context.py
COPY --from=ghcr.io/mll-lab-nu/efe:agenticsts-files-0.1.5@sha256:84f1bcb177f368ec647547952b9ed7411cf0291b9ccd2df664f6aa913e98346b /assets/ /srv/assets/
COPY --from=ghcr.io/mll-lab-nu/efe:agenticsts-files-0.1.5@sha256:84f1bcb177f368ec647547952b9ed7411cf0291b9ccd2df664f6aa913e98346b /native_transport.py /srv/native_transport.py
COPY instance.json /srv/instance.json
WORKDIR /srv
CMD ["python3", "/srv/native_transport.py", "--sidecar"]
