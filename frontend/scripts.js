const API_URL = "http://127.0.0.1:8000/procure";

const analyzeBtn = document.getElementById("analyzeBtn");
const loading = document.getElementById("loading");
const results = document.getElementById("results");

const queryInput = document.getElementById("query");

const domain = document.getElementById("domain");
const budget = document.getElementById("budget");
const purpose = document.getElementById("purpose");

const productsDiv = document.getElementById("products");
const recommendationDiv = document.getElementById("recommendation");
const alternativesDiv = document.getElementById("alternatives");

const pipeline = [
    document.getElementById("step1"),
    document.getElementById("step2"),
    document.getElementById("step3"),
    document.getElementById("step4"),
    document.getElementById("step5"),
    document.getElementById("step6")
];

function resetPipeline() {

    pipeline.forEach(step => {

        step.classList.remove("pipeline-active");
        step.classList.remove("pipeline-done");

    });

}

async function animatePipeline() {

    resetPipeline();

    for (let i = 0; i < pipeline.length; i++) {

        pipeline[i].classList.add("pipeline-active");

        await new Promise(resolve => setTimeout(resolve, 500));

        pipeline[i].classList.remove("pipeline-active");
        pipeline[i].classList.add("pipeline-done");

    }

}

function getSpec(product, key) {

    if (!product.specifications) return "N/A";

    return product.specifications[key] ||
           product.specifications[key.toLowerCase()] ||
           product.specifications[key.toUpperCase()] ||
           "N/A";

}

function createProductCard(product) {

    return `
    <div class="col-lg-4 mb-4 fade-in">

        <div class="card product-card shadow">

            <div class="product-header">

                <h5>${product.name}</h5>

            </div>

            <div class="product-body">

                <div class="price">

                    ₹${product.price}

                </div>

                <div class="seller">

                    Seller : ${product.seller}

                </div>

                <div class="spec">

                    💻 CPU :
                    <strong>${getSpec(product,"CPU")}</strong>

                </div>

                <div class="spec">

                    🎮 GPU :
                    <strong>${getSpec(product,"GPU")}</strong>

                </div>

                <div class="spec">

                    🧠 RAM :
                    <strong>${getSpec(product,"RAM")}</strong>

                </div>

                <div class="spec">

                    📦 Availability :
                    <strong>${product.availability}</strong>

                </div>

                <div class="spec">

                    🌐 Source :
                    <strong>${product.source}</strong>

                </div>

                ${
                    product.product_url
                    ?
                    `<a
                        href="${product.product_url}"
                        target="_blank"
                        class="btn btn-primary btn-view mt-3"
                    >
                    View Product
                    </a>`
                    :
                    ""
                }

            </div>

        </div>

    </div>
    `;

}

function createAlternativeCard(product) {

    return `
    <div class="col-lg-4 mb-4 fade-in">

        <div class="card alt-card">

            <div class="card-body">

                <h5>${product.name}</h5>

                <p class="price">

                    ₹${product.price}

                </p>

                <p>

                    ${product.seller}

                </p>

                ${
                    product.product_url
                    ?
                    `<a
                        href="${product.product_url}"
                        target="_blank"
                        class="btn btn-outline-primary"
                    >
                    View
                    </a>`
                    :
                    ""
                }

            </div>

        </div>

    </div>
    `;

}

function renderRecommendation(best) {

    recommendationDiv.innerHTML = `
        <div class="recommend-card fade-in">

            <h2>

                ${best.name}

            </h2>

            <div class="score">

                AI Score :
                ${best.score ?? "N/A"}

            </div>

            <p>

                <strong>Seller :</strong>
                ${best.seller}

            </p>

            <p>

                <strong>Price :</strong>
                ₹${best.price}

            </p>

            <p>

                <strong>CPU :</strong>
                ${getSpec(best,"CPU")}

            </p>

            <p>

                <strong>GPU :</strong>
                ${getSpec(best,"GPU")}

            </p>

            <p>

                <strong>RAM :</strong>
                ${getSpec(best,"RAM")}

            </p>

            <p>

                ${
                    best.justification ??
                    "Chosen as the best product after AI ranking."
                }

            </p>

            ${
                best.product_url
                ?
                `<a
                    href="${best.product_url}"
                    target="_blank"
                    class="btn btn-success"
                >
                Open Product
                </a>`
                :
                ""
            }

        </div>
    `;

}

analyzeBtn.addEventListener("click", async () => {

    const query = queryInput.value.trim();

    if (!query) {

        alert("Please enter a procurement request.");

        return;

    }

    results.classList.add("d-none");

    loading.classList.remove("d-none");

    animatePipeline();

    try {

        const response = await fetch(API_URL, {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify({

                raw_query: query

            })

        });

        if (!response.ok) {

            throw new Error("Backend error");

        }

        const data = await response.json();

        loading.classList.add("d-none");

        results.classList.remove("d-none");

        const intent = data.intent || data.procurement_intent || {};

        domain.innerText = intent.domain || "General";

        budget.innerText = intent.budget || "N/A";

        purpose.innerText = intent.purpose || "N/A";

        const products =
            data.products ||
            data.extracted_products ||
            [];

        productsDiv.innerHTML = "";

        products.forEach(product => {

            productsDiv.innerHTML += createProductCard(product);

        });

        let best =
            data.recommendation ||
            data.best_product ||
            data.best ||
            products[0];

        renderRecommendation(best);

        alternativesDiv.innerHTML = "";

        products
            .filter(p => p.name !== best.name)
            .forEach(product => {

                alternativesDiv.innerHTML += createAlternativeCard(product);

            });

    }

    catch(error){

        loading.classList.add("d-none");

        alert("Unable to connect to backend.");

        console.error(error);

    }

});