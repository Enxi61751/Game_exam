FROM docker.io/library/python:3.12.10-slim-bookworm@sha256:fd95fa221297a88e1cf49c55ec1828edd7c5a428187e67b5d1805692d11588db
ENV PYTHONUNBUFFERED=1
COPY --from=ghcr.io/mll-lab-nu/efe:llm4cardgame-files-0.3.0@sha256:7383e29c092b7af420f53c3ce7c3000f5209326a81518d87b4925b33d8486473 /requirements.txt /srv/requirements.txt
RUN pip install --no-cache-dir --no-deps "rlcard @ https://files.pythonhosted.org/packages/d4/d2/6bb5b8d6743c7846a03187cf7d5d7cb73cee94aa129a57f449310bdf33be/rlcard-1.2.0.tar.gz#sha256=d8e74211cecb44e9b1ee37c18a9014fa5c5549af5f4fc25cd643eb591e15520b" \
    && pip install --no-cache-dir --no-deps -r /srv/requirements.txt && pip check
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.8.0@sha256:61e8825c7d0e60ba595c4714165e726b6c1cbd49b0e4ddcd673c8b84d167e78c /server.py /srv/server.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.8.0@sha256:61e8825c7d0e60ba595c4714165e726b6c1cbd49b0e4ddcd673c8b84d167e78c /contracts.py /srv/contracts.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.8.0@sha256:61e8825c7d0e60ba595c4714165e726b6c1cbd49b0e4ddcd673c8b84d167e78c /config_schema.py /srv/config_schema.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.8.0@sha256:61e8825c7d0e60ba595c4714165e726b6c1cbd49b0e4ddcd673c8b84d167e78c /reducers.py /srv/reducers.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.8.0@sha256:61e8825c7d0e60ba595c4714165e726b6c1cbd49b0e4ddcd673c8b84d167e78c /encoding.py /srv/encoding.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.8.0@sha256:61e8825c7d0e60ba595c4714165e726b6c1cbd49b0e4ddcd673c8b84d167e78c /recording.py /srv/recording.py
COPY --from=ghcr.io/mll-lab-nu/efe:llm4cardgame-match-files-0.2.2@sha256:277e8d189255352439367f63df4271297a4aeeedc8606411d04feff52335b2d9 /adapter.py /srv/adapter.py
COPY --from=ghcr.io/mll-lab-nu/efe:llm4cardgame-match-files-0.2.2@sha256:277e8d189255352439367f63df4271297a4aeeedc8606411d04feff52335b2d9 /instance_schema.py /srv/instance_schema.py
COPY --from=ghcr.io/mll-lab-nu/efe:llm4cardgame-files-0.3.0@sha256:7383e29c092b7af420f53c3ce7c3000f5209326a81518d87b4925b33d8486473 /adapter.py /srv/single_hand.py
COPY --from=ghcr.io/mll-lab-nu/efe:llm4cardgame-match-files-0.2.2@sha256:277e8d189255352439367f63df4271297a4aeeedc8606411d04feff52335b2d9 /vendor/ /srv/vendor/
COPY instance.json /srv/instance.json
WORKDIR /srv
CMD ["python3", "/srv/server.py"]

COPY --from=ghcr.io/mll-lab-nu/efe:llm4cardgame-match-files-0.2.2@sha256:277e8d189255352439367f63df4271297a4aeeedc8606411d04feff52335b2d9 /card_renderer.py /srv/card_renderer.py
COPY --from=ghcr.io/mll-lab-nu/efe:llm4cardgame-match-files-0.2.2@sha256:277e8d189255352439367f63df4271297a4aeeedc8606411d04feff52335b2d9 /assets/ /srv/assets/
