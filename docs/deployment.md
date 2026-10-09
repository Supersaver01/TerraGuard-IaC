# Deployment

Run locally with Python 3.11 or newer. The Docker image uses a non-root user, drops Linux capabilities and runs with a read-only root filesystem in Compose. For CI, use ephemeral runners and upload reports only to access-controlled storage. Review the container base image and dependency updates before production use.
