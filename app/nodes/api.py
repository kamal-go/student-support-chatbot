import os
from urllib.request import urlopen
from urllib.error import HTTPError, URLError

from dotenv import load_dotenv
from app.state import ChatState

load_dotenv()


def api_node(state: ChatState):

    health_url = os.getenv("PORTAL_HEALTH_URL")

    if not health_url:
        return {
            "context": "Portal health-check URL is not configured."
        }

    try:
        with urlopen(health_url, timeout=5) as response:

            status_code = response.status

            if 200 <= status_code < 400:
                context = (
                    f"The portal is responding normally. "
                    f"HTTP status code: {status_code}."
                )
            else:
                context = (
                    f"The portal returned an unexpected status: "
                    f"{status_code}."
                )

    except HTTPError as error:

        context = (
            f"The portal responded with HTTP error "
            f"{error.code}."
        )

    except URLError:
        context = "The portal could not be reached."

    except TimeoutError:
        context = "The portal health check timed out."

    except Exception:
        context = "An unexpected error occurred during the health check."

    return {"context": context}
