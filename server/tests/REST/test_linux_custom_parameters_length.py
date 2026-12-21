#
# Copyright (c) 2026 Virtual Cable S.L.U.
# All rights reserved.
#
# Redistribution and use in source and binary forms, with or without modification,
# are permitted provided that the following conditions are met:
#
#    * Redistributions of source code must retain the above copyright notice,
#      this list of conditions and the following disclaimer.
#    * Redistributions in binary form must reproduce the above copyright notice,
#      this list of conditions and the following disclaimer in the documentation
#      and/or other materials provided with the distribution.
#    * Neither the name of Virtual Cable S.L.U. nor the names of its contributors
#      may be used to endorse or promote products derived from this software
#      without specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
# AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
# IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
# DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
# FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
# DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
# SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
# CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
# OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
# OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
"""
Length of the Linux and macOS client custom parameters fields, as the admin form gets it.

The admin form takes its maxlength from the ``gui.length`` that
``transports/gui/<type>`` sends for each field. A long xfreerdp option set
does not fit in the former 256 characters.

Author: Andres Schumann, aschumann at virtualcable dot es
"""

import typing

from ..utils import rest

RDP_TRANSPORT: typing.Final[str] = 'RDPTransport'
LINUX_CUSTOM_PARAMETERS: typing.Final[str] = 'lnx_custom_parameters'
MAC_CUSTOM_PARAMETERS: typing.Final[str] = 'mac_custom_parameters'
MIN_LENGTH: typing.Final[int] = 1024


class LinuxCustomParametersLengthTest(rest.test.RESTTestCase):
    def test_linux_custom_parameters_fits_long_option_sets(self) -> None:
        self.login()
        response = self.client.rest_get(f'transports/gui/{RDP_TRANSPORT}')
        self.assertEqual(response.status_code, 200, response.content)
        fields = {element['name']: element for element in response.json()}
        self.assertIn(LINUX_CUSTOM_PARAMETERS, fields)
        self.assertGreaterEqual(fields[LINUX_CUSTOM_PARAMETERS]['gui']['length'], MIN_LENGTH)

    def test_mac_custom_parameters_fits_long_option_sets(self) -> None:
        self.login()
        response = self.client.rest_get(f'transports/gui/{RDP_TRANSPORT}')
        self.assertEqual(response.status_code, 200, response.content)
        fields = {element['name']: element for element in response.json()}
        self.assertIn(MAC_CUSTOM_PARAMETERS, fields)
        self.assertGreaterEqual(fields[MAC_CUSTOM_PARAMETERS]['gui']['length'], MIN_LENGTH)
