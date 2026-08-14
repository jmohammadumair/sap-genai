sap.ui.define([
    "sap/ui/core/mvc/Controller",
    "sap/m/MessageToast"
], function (Controller, MessageToast) {
    "use strict";

    return Controller.extend("sapsupportcopilotui.controller.Main", {
        onInit: function () {
            // Initialization if needed
        },

        onAskAI: function () {
            var oView = this.getView();
            var oInput = oView.byId("problemInput");
            var oResponseText = oView.byId("responseText");
            var oShimmer = oView.byId("shimmerLoader");
            var oButton = oView.byId("askButton");

            var sQuery = oInput.getValue().trim();

            if (!sQuery) {
                MessageToast.show("Please describe your SAP problem first.", {
                    duration: 3000,
                    width: "25em"
                });
                return;
            }

            // Disable button, clear current response text, show loading shimmer
            oButton.setEnabled(false);
            oResponseText.setHtmlText("");
            oShimmer.setVisible(true);

            // Establish direct connection to FastAPI backend running on port 8000
            fetch("http://127.0.0.1:8000/api/support", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    question: sQuery
                })
            })
            .then(function (oResponse) {
                if (!oResponse.ok) {
                    throw new Error("HTTP error " + oResponse.status);
                }
                return oResponse.json();
            })
            .then(function (oData) {
                console.log("FastAPI backend reply received:", oData);
                
                // Formatted answer using standard supported <p> tags
                var sFormattedAnswer = "<p>" + oData.answer + "</p>";

                // Hide shimmer, update response text
                oShimmer.setVisible(false);
                oResponseText.setHtmlText(sFormattedAnswer);
                
                oButton.setEnabled(true);
            })
            .catch(function (oError) {
                oShimmer.setVisible(false);
                MessageToast.show("Failed to connect to FastAPI backend: " + oError.message, {
                    duration: 5000,
                    width: "30em"
                });
                oButton.setEnabled(true);
            });
        }
    });
});