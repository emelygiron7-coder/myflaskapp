const ctx = document.getElementById('reviewsChart');

new Chart(ctx, {
  type: 'bar',
  data: {
    labels: ['Highlighter', 'Face Mask', 'Skincare', 'Makeup Remover', 'Blush'],
    datasets: [{
      label: 'Total Reviews by Category',
      data: [11393, 6202, 5483, 5483, 686],
      backgroundColor: [
        '#e8c7b8',
        '#c8a27c',
        '#9a8878',
        '#bfa59b',
        '#4a3f35'
      ],
      borderRadius: 8
    }]
  },
  options: {
    responsive: true,
    scales: {
      y: { beginAtZero: true }
    }
  }
});
