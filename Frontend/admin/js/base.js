document.addEventListener("DOMContentLoaded", () => {
	document.querySelectorAll("[data-confirm]").forEach((element) => {
		element.addEventListener("click", (event) => {
			const message = element.getAttribute("data-confirm") || "Yakin?";
			if (!window.confirm(message)) {
				event.preventDefault();
			}
		});
	});
});
